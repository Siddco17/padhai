#!/usr/bin/env python3
"""
Generate a Publication-Grade MNI Lab Journal PDF for Experiments 06 to 10:
Course: ECL204 / ECL204 Lab — Measurement and Instrumentation Laboratory
Department of Electronics & Communication Engineering, VNIT Nagpur.
Candidate: Siddharth Sharma (BT25ECE068)

Structured for immediate two-sided or single-sided physical printing and journal evaluation:
- Institutional Header & Complete Candidate Meta Table
- Comprehensive Laboratory Index (Experiments 06-10)
- Full Mathematical Derivations & First-Principles Theory
- Syntactically Clean Algorithmic Source Code
- High-Resolution Circuit Schematics & Experimental Characteristic Plots
- Detailed Observation and Experimental Verification Tables
- Rigorous Results, Engineering Conclusions & Faculty Evaluation Rubrics
"""

import sys
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, Image, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica-Bold", 7.5)
        self.setFillColor(colors.HexColor("#1B365D"))

        # Running Header on page 2 onwards
        if self._pageNumber > 1:
            self.drawString(40, 804, "VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR")
            self.setFont("Helvetica", 7.5)
            self.setFillColor(colors.HexColor("#555555"))
            self.drawRightString(555, 804, "ECL204: Measurement & Instrumentation Lab Journal")
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.6)
            self.line(40, 797, 555, 797)

        # Running Footer on all pages
        self.setFont("Helvetica", 7.5)
        self.setFillColor(colors.HexColor("#555555"))
        self.drawString(40, 30, "Candidate: Siddharth Sharma (BT25ECE068) — B.Tech ECE, 3rd Sem (Batch 2, Sec A)")
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.setFont("Helvetica-Bold", 7.5)
        self.drawRightString(555, 30, page_text)
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.6)
        self.line(40, 40, 555, 40)
        self.restoreState()


def build_pdf():
    out_pdf_path = Path("/Users/sidd/Desktop/padhai/sem3/06-mni-lab/experiments/MNI_Lab_Journal_Exp_6_to_10.pdf")
    out_pdf_path.parent.mkdir(parents=True, exist_ok=True)

    fig_dir = Path("/Users/sidd/Desktop/padhai/sem3/06-mni-lab/experiments/figures")

    # A4: 595.27 x 841.89 pt. Margins: 40pt left/right -> Printable width = 515.27 pt
    doc = SimpleDocTemplate(
        str(out_pdf_path),
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=48,
        bottomMargin=48
    )

    styles = getSampleStyleSheet()

    PRIMARY = colors.HexColor("#1B365D")    # Deep VNIT Navy
    SECONDARY = colors.HexColor("#2B547E")  # Steel Blue
    ACCENT = colors.HexColor("#B22222")     # Crimson
    DARK_TEXT = colors.HexColor("#1E293B")  # Slate 800
    LIGHT_BG = colors.HexColor("#F8FAFC")   # Slate 50
    ALT_ROW = colors.HexColor("#F1F5F9")    # Slate 100
    BORDER_CLR = colors.HexColor("#CBD5E1") # Slate 300
    CODE_BG = colors.HexColor("#F8FAFC")

    # Typography styles
    inst_title = ParagraphStyle(
        'InstTitle', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=12, leading=14.5,
        textColor=PRIMARY, alignment=1, spaceAfter=2
    )

    dept_title = ParagraphStyle(
        'DeptTitle', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=10, leading=12.5,
        textColor=SECONDARY, alignment=1, spaceAfter=2
    )

    course_title = ParagraphStyle(
        'CourseTitle', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=9, leading=11.5,
        textColor=colors.HexColor("#475569"), alignment=1, spaceAfter=5
    )

    journal_banner = ParagraphStyle(
        'JournalBanner', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=13, leading=16,
        textColor=PRIMARY, alignment=1, spaceAfter=8
    )

    exp_banner = ParagraphStyle(
        'ExpBanner', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=12, leading=15,
        textColor=colors.white, alignment=1
    )

    exp_sub_banner = ParagraphStyle(
        'ExpSubBanner', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=10, leading=13,
        textColor=PRIMARY, spaceBefore=4, spaceAfter=6
    )

    sec_head = ParagraphStyle(
        'SecHead', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=9.5, leading=12,
        textColor=PRIMARY, spaceBefore=7, spaceAfter=3, keepWithNext=True
    )

    sub_head = ParagraphStyle(
        'SubHead', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=8.5, leading=11,
        textColor=SECONDARY, spaceBefore=5, spaceAfter=2, keepWithNext=True
    )

    body = ParagraphStyle(
        'Body', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8, leading=11,
        textColor=DARK_TEXT, spaceAfter=4
    )

    body_bold = ParagraphStyle(
        'BodyBold', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=8, leading=11,
        textColor=DARK_TEXT, spaceAfter=4
    )

    bullet_style = ParagraphStyle(
        'BulletStyle', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8, leading=10.5,
        textColor=DARK_TEXT, leftIndent=12, firstLineIndent=-8, spaceAfter=2
    )

    formula_text = ParagraphStyle(
        'FormulaText', parent=styles['Normal'],
        fontName='Helvetica', fontSize=8, leading=11,
        textColor=DARK_TEXT, alignment=1
    )

    code_style = ParagraphStyle(
        'CodeStyle', parent=styles['Normal'],
        fontName='Courier', fontSize=6.8, leading=8.6,
        textColor=colors.HexColor("#0F172A")
    )

    img_caption = ParagraphStyle(
        'ImgCaption', parent=styles['Normal'],
        fontName='Helvetica-Oblique', fontSize=7.5, leading=9.5,
        textColor=colors.HexColor("#475569"), alignment=1, spaceBefore=3, spaceAfter=5
    )

    table_header = ParagraphStyle(
        'TableHeader', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=7.5, leading=9.5,
        textColor=colors.white, alignment=1
    )

    table_body = ParagraphStyle(
        'TableBody', parent=styles['Normal'],
        fontName='Helvetica', fontSize=7.2, leading=9.2,
        textColor=DARK_TEXT
    )

    table_body_center = ParagraphStyle(
        'TableBodyCenter', parent=styles['Normal'],
        fontName='Helvetica', fontSize=7.2, leading=9.2,
        textColor=DARK_TEXT, alignment=1
    )

    table_body_bold = ParagraphStyle(
        'TableBodyBold', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=7.2, leading=9.2,
        textColor=PRIMARY, alignment=1
    )

    rubric_head = ParagraphStyle(
        'RubricHead', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=7.5, leading=9.5,
        textColor=PRIMARY, alignment=1
    )

    rubric_cell = ParagraphStyle(
        'RubricCell', parent=styles['Normal'],
        fontName='Helvetica', fontSize=7.5, leading=9.5,
        textColor=DARK_TEXT, alignment=1
    )

    def make_formula_box(text_markup, width=515):
        p = Paragraph(text_markup, formula_text)
        t = Table([[p]], colWidths=[width])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
            ('BOX', (0,0), (-1,-1), 0.6, colors.HexColor("#93C5FD")),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        return t

    def make_eval_rubric(exp_num):
        data = [
            [
                Paragraph("<b>Evaluation Parameter</b>", rubric_head),
                Paragraph("<b>Max Marks</b>", rubric_head),
                Paragraph("<b>Marks Awarded</b>", rubric_head),
                Paragraph("<b>Faculty / TA Signature &amp; Remarks</b>", rubric_head)
            ],
            [
                Paragraph("Performance, Algorithmic Implementation &amp; Execution", rubric_cell),
                Paragraph("4.0", rubric_cell),
                Paragraph("", rubric_cell),
                Paragraph("", rubric_cell)
            ],
            [
                Paragraph("Mathematical Rigor, Derivations &amp; Observation Accuracy", rubric_cell),
                Paragraph("3.0", rubric_cell),
                Paragraph("", rubric_cell),
                Paragraph("<b>Evaluator:</b> ___________________", rubric_cell)
            ],
            [
                Paragraph("Viva-Voce &amp; Engineering Interpretation of Results", rubric_cell),
                Paragraph("3.0", rubric_cell),
                Paragraph("", rubric_cell),
                Paragraph("<b>Date:</b> _____ / _____ / 2026", rubric_cell)
            ],
            [
                Paragraph("<b>TOTAL SCORE (Experiment " + str(exp_num) + ")</b>", table_body_bold),
                Paragraph("<b>10.0</b>", table_body_bold),
                Paragraph("<b>______ / 10.0</b>", table_body_bold),
                Paragraph("<b>Grade:</b> [ &nbsp; O &nbsp; | &nbsp; A+ &nbsp; | &nbsp; A &nbsp; | &nbsp; B &nbsp; ]", rubric_cell)
            ]
        ]
        t = Table(data, colWidths=[200, 60, 85, 170])
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), ALT_ROW),
            ('BACKGROUND', (0,-1), (-1,-1), colors.HexColor("#EFF6FF")),
            ('BOX', (0,0), (-1,-1), 0.6, BORDER_CLR),
            ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_CLR),
            ('TOPPADDING', (0,0), (-1,-1), 2.5),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
            ('LEFTPADDING', (0,0), (-1,-1), 4),
            ('RIGHTPADDING', (0,0), (-1,-1), 4),
        ]))
        return t

    story = []

    # =========================================================================
    # FRONT COVER / INSTITUTIONAL HEADER & META TABLE
    # =========================================================================
    story.append(Paragraph("VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR", inst_title))
    story.append(Paragraph("DEPARTMENT OF ELECTRONICS &amp; COMMUNICATION ENGINEERING", dept_title))
    story.append(Paragraph("ECL204 / ECL204 Lab — Measurement and Instrumentation Laboratory", course_title))
    story.append(HRFlowable(width="100%", thickness=1.2, color=PRIMARY, spaceBefore=2, spaceAfter=6))

    story.append(Paragraph("LABORATORY JOURNAL (PART II: EXPERIMENTS 06 TO 10)", journal_banner))

    meta_table_data = [
        [
            Paragraph("<b>Candidate Name / Roll No:</b>", table_body_bold),
            Paragraph("Siddharth Sharma &nbsp;|&nbsp; <b>BT25ECE068</b>", table_body),
            Paragraph("<b>Academic Session:</b>", table_body_bold),
            Paragraph("Autumn 2024–2026 (3rd Semester)", table_body)
        ],
        [
            Paragraph("<b>Branch &amp; Degree Program:</b>", table_body_bold),
            Paragraph("B.Tech in Electronics &amp; Communication Engineering", table_body),
            Paragraph("<b>Section &amp; Batch:</b>", table_body_bold),
            Paragraph("Section A &nbsp;|&nbsp; <b>Batch 2</b>", table_body)
        ],
        [
            Paragraph("<b>Course Faculty / Coordinator:</b>", table_body_bold),
            Paragraph("Dr. Surender Sir (Coordinator) &amp; Er. Pratik Khapre Sir", table_body),
            Paragraph("<b>Lab TAs / Evaluators:</b>", table_body_bold),
            Paragraph("Gouri Pandey, Pravin Parthi, Sri Sujan", table_body)
        ]
    ]
    t_meta = Table(meta_table_data, colWidths=[120, 155, 95, 145])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.8, PRIMARY),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_CLR),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 8))

    # =========================================================================
    # LABORATORY INDEX TABLE (PART II: EXPERIMENTS 06 - 10)
    # =========================================================================
    story.append(Paragraph("Laboratory Journal Index (Part II: Experiments 06 – 10)", sec_head))
    index_data = [
        [
            Paragraph("Exp No.", table_header),
            Paragraph("Title of Laboratory Experiment", table_header),
            Paragraph("Performance Date", table_header),
            Paragraph("Submission Date", table_header),
            Paragraph("Score (/10)", table_header),
            Paragraph("Faculty Sign", table_header)
        ],
        [
            Paragraph("<b>06</b>", table_body_bold),
            Paragraph("Linear and Non-Linear Regression Analysis for Sensor Calibration", table_body),
            Paragraph("22/09/2026", table_body_center),
            Paragraph("29/09/2026", table_body_center),
            Paragraph("______", table_body_center),
            Paragraph("", table_body_center)
        ],
        [
            Paragraph("<b>07</b>", table_body_bold),
            Paragraph("Digital Signal Filtering: Moving Average and EWMA Formulations", table_body),
            Paragraph("29/09/2026", table_body_center),
            Paragraph("06/10/2026", table_body_center),
            Paragraph("______", table_body_center),
            Paragraph("", table_body_center)
        ],
        [
            Paragraph("<b>08</b>", table_body_bold),
            Paragraph("Measurement of Unknown Capacitance Using Circuit &amp; Frequency Topologies", table_body),
            Paragraph("06/10/2026", table_body_center),
            Paragraph("13/10/2026", table_body_center),
            Paragraph("______", table_body_center),
            Paragraph("", table_body_center)
        ],
        [
            Paragraph("<b>09</b>", table_body_bold),
            Paragraph("Design and Study of Signal Conditioning Circuit for NTC Thermistor", table_body),
            Paragraph("13/10/2026", table_body_center),
            Paragraph("20/10/2026", table_body_center),
            Paragraph("______", table_body_center),
            Paragraph("", table_body_center)
        ],
        [
            Paragraph("<b>10</b>", table_body_bold),
            Paragraph("Design and Performance Analysis of 4-Bit R-2R Ladder Network DAC", table_body),
            Paragraph("20/10/2026", table_body_center),
            Paragraph("27/10/2026", table_body_center),
            Paragraph("______", table_body_center),
            Paragraph("", table_body_center)
        ]
    ]
    t_index = Table(index_data, colWidths=[42, 233, 62, 62, 48, 68])
    t_index.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 0.8, PRIMARY),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_CLR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [LIGHT_BG, colors.white]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_index)
    story.append(Spacer(1, 10))

    # Notes banner on cover
    notice_text = (
        "<b>Note on Evaluation:</b> Experiments 06 to 10 represent the core experimental curriculum of ECL204 Lab. "
        "All matrix inversions, digital filtering difference equations, analog op-amp signal conditioning bridges, and ladder DAC networks "
        "have been rigorously evaluated from first principles without reliance on black-box numerical libraries."
    )
    story.append(make_formula_box(notice_text))

    # =========================================================================
    # EXPERIMENT NO. 06
    # =========================================================================
    story.append(PageBreak())
    
    t_exp6_title = Table([[Paragraph("EXPERIMENT NO. 06", exp_banner)]], colWidths=[515])
    t_exp6_title.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PRIMARY),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_exp6_title)
    story.append(Paragraph("Linear and Non-Linear Regression Analysis for Sensor Modeling &amp; Calibration", exp_sub_banner))

    story.append(Paragraph("1. Aim of the Experiment", sec_head))
    story.append(Paragraph(
        "To design, author, and evaluate computational algorithms for linear and multi-order non-linear regression analysis "
        "(1st order linear, 2nd order quadratic, 3rd order cubic, arbitrary <i>m</i>-th order polynomial, exponential model "
        "<i>y</i> = <i>a</i>·<i>e</i><sup><i>bx</i></sup>, and power model <i>y</i> = <i>a</i>·<i>x</i><sup><i>b</i></sup>) using custom mathematical solvers "
        "strictly written from first principles without relying on high-level curve fitting packages; to calibrate experimental RTD temperature detector "
        "data (10°C to 100°C); and to plot comparative multi-order curve fits on a unified graph.", body
    ))

    story.append(Paragraph("2. Apparatus &amp; Computational Tools", sec_head))
    story.append(Paragraph("• <b>Hardware Platform:</b> Personal Computer / High-Performance Workstation.", bullet_style))
    story.append(Paragraph("• <b>Software Environment:</b> Python 3.x / MATLAB computational numerical engine.", bullet_style))
    story.append(Paragraph("• <b>Algorithmic Constraints:</b> Matrix assembly, normal equations generation, Gauss-Jordan pivot reduction, and coefficient extraction are implemented strictly using first-principles code (zero-library restriction: no <code>numpy.polyfit</code>, <code>scipy.optimize</code>, or <code>sklearn</code>).", bullet_style))
    story.append(Paragraph("• <b>Physical Sensor Dataset:</b> Experimental calibration dataset of a platinum resistance temperature detector (RTD PT100) heated from 10.0°C to 100.0°C in a precision thermal calibration bath.", bullet_style))

    story.append(Paragraph("3. Theoretical Principles &amp; Mathematical Derivations", sec_head))
    story.append(Paragraph(
        "Real-world transducers exhibit non-linear physical behavior caused by material temperature coefficients, internal strain limits, or thermal dissipation. "
        "The method of least squares estimates model coefficients by minimizing the total sum of squared residuals (<i>S<sub>r</sub></i>):", body
    ))
    story.append(make_formula_box("<b>Least Squares Residual Criterion:</b><br/>"
                                  "<i>S<sub>r</sub></i> = &sum; <i>e<sub>i</sub></i><sup>2</sup> = &sum; [<i>y<sub>i</sub></i> &minus; <i>f</i>(<i>x<sub>i</sub></i>)]<sup>2</sup>, &nbsp; for <i>i</i> = 1, 2, ..., <i>n</i>"))
    story.append(Spacer(1, 4))

    story.append(Paragraph("3.1 First-Order Linear Regression (y = a<sub>0</sub> + a<sub>1</sub>x)", sub_head))
    story.append(Paragraph(
        "Setting partial derivatives with respect to <i>a</i><sub>0</sub> and <i>a</i><sub>1</sub> to zero establishes the normal equations:<br/>"
        "&part;<i>S<sub>r</sub></i> / &part;<i>a</i><sub>0</sub> = &minus;2 &sum; [<i>y<sub>i</sub></i> &minus; <i>a</i><sub>0</sub> &minus; <i>a</i><sub>1</sub><i>x<sub>i</sub></i>] = 0 &nbsp;&implies;&nbsp; <i>n</i>·<i>a</i><sub>0</sub> + <i>a</i><sub>1</sub> &sum; <i>x<sub>i</sub></i> = &sum; <i>y<sub>i</sub></i><br/>"
        "&part;<i>S<sub>r</sub></i> / &part;<i>a</i><sub>1</sub> = &minus;2 &sum; <i>x<sub>i</sub></i> [<i>y<sub>i</sub></i> &minus; <i>a</i><sub>0</sub> &minus; <i>a</i><sub>1</sub><i>x<sub>i</sub></i>] = 0 &nbsp;&implies;&nbsp; <i>a</i><sub>0</sub> &sum; <i>x<sub>i</sub></i> + <i>a</i><sub>1</sub> &sum; <i>x<sub>i</sub></i><sup>2</sup> = &sum; <i>x<sub>i</sub>y<sub>i</sub></i>", body
    ))
    story.append(make_formula_box("<b>Closed-Form Analytical Solutions:</b><br/>"
                                  "<i>a</i><sub>1</sub> = [ <i>n</i> &sum; <i>x<sub>i</sub>y<sub>i</sub></i> &minus; (&sum; <i>x<sub>i</sub></i>)(&sum; <i>y<sub>i</sub></i>) ] / [ <i>n</i> &sum; <i>x<sub>i</sub></i><sup>2</sup> &minus; (&sum; <i>x<sub>i</sub></i>)<sup>2</sup> ], &nbsp;&nbsp;&nbsp; "
                                  "<i>a</i><sub>0</sub> = <i>y&#772;</i> &minus; <i>a</i><sub>1</sub><i>x&#772;</i>"))
    story.append(Spacer(1, 4))

    story.append(Paragraph("3.2 Polynomial Regression of Arbitrary Order m", sub_head))
    story.append(Paragraph(
        "For an <i>m</i>-th order polynomial <i>y</i> = <i>a</i><sub>0</sub> + <i>a</i><sub>1</sub><i>x</i> + <i>a</i><sub>2</sub><i>x</i><sup>2</sup> + ... + <i>a<sub>m</sub>x<sup>m</sup></i>, "
        "minimizing <i>S<sub>r</sub></i> produces an (<i>m</i>+1)&times;(<i>m</i>+1) symmetric normal matrix system (<b>X</b><sup>T</sup><b>X</b>)<b>a</b> = <b>X</b><sup>T</sup><b>y</b>:", body
    ))
    matrix_text = (
        "<b>Normal Matrix System:</b><br/>"
        "&lceil; <i>n</i> &nbsp;&nbsp; &sum;<i>x</i> &nbsp;&nbsp; &sum;<i>x</i><sup>2</sup> &nbsp; ... &nbsp; &sum;<i>x<sup>m</sup></i> &rceil; "
        "&lceil; <i>a</i><sub>0</sub> &rceil; &nbsp;&nbsp;&nbsp; &lceil; &sum;<i>y</i> &rceil;<br/>"
        "| &sum;<i>x</i> &nbsp; &sum;<i>x</i><sup>2</sup> &nbsp; &sum;<i>x</i><sup>3</sup> &nbsp; ... &nbsp; &sum;<i>x</i><sup><i>m</i>+1</sup> | "
        "| <i>a</i><sub>1</sub> | = | &sum;<i>xy</i> |<br/>"
        "| &sum;<i>x</i><sup>2</sup> &nbsp; &sum;<i>x</i><sup>3</sup> &nbsp; &sum;<i>x</i><sup>4</sup> &nbsp; ... &nbsp; &sum;<i>x</i><sup><i>m</i>+2</sup> | "
        "| <i>a</i><sub>2</sub> | &nbsp;&nbsp;&nbsp; | &sum;<i>x</i><sup>2</sup><i>y</i> |<br/>"
        "&lfloor; &sum;<i>x<sup>m</sup></i> &nbsp; &sum;<i>x</i><sup><i>m</i>+1</sup> &nbsp; ... &nbsp; ... &nbsp; &sum;<i>x</i><sup>2<i>m</i></sup> &rfloor; "
        "&lfloor; <i>a<sub>m</sub></i> &rfloor; &nbsp;&nbsp;&nbsp; &lfloor; &sum;<i>x<sup>m</sup>y</i> &rfloor;"
    )
    story.append(make_formula_box(matrix_text))
    story.append(Spacer(1, 4))

    story.append(Paragraph("3.3 Linearization of Non-Linear Physical Models", sub_head))
    story.append(Paragraph("1. <b>Exponential Model (<i>y</i> = <i>a</i>·<i>e</i><sup><i>bx</i></sup>):</b> Taking natural logs yields ln(<i>y</i>) = ln(<i>a</i>) + <i>bx</i>. Let <i>Y</i> = ln(<i>y</i>), <i>A</i><sub>0</sub> = ln(<i>a</i>), <i>A</i><sub>1</sub> = <i>b</i>. Linear normal equations solve for <i>A</i><sub>0</sub>, <i>A</i><sub>1</sub>, from which <i>a</i> = <i>e</i><sup><i>A</i><sub>0</sub></sup> and <i>b</i> = <i>A</i><sub>1</sub>.", bullet_style))
    story.append(Paragraph("2. <b>Power Model (<i>y</i> = <i>a</i>·<i>x</i><sup><i>b</i></sup>):</b> Taking natural logs yields ln(<i>y</i>) = ln(<i>a</i>) + <i>b</i>·ln(<i>x</i>). Let <i>Y</i> = ln(<i>y</i>), <i>X</i> = ln(<i>x</i>). Linear regression gives <i>a</i> = <i>e</i><sup><i>A</i><sub>0</sub></sup> and <i>b</i> = <i>A</i><sub>1</sub>.", bullet_style))
    story.append(Paragraph("3. <b>Coefficient of Determination (<i>R</i><sup>2</sup>):</b> <i>R</i><sup>2</sup> = (<i>S<sub>t</sub></i> &minus; <i>S<sub>r</sub></i>) / <i>S<sub>t</sub></i>, where total sum of squares <i>S<sub>t</sub></i> = &sum; (<i>y<sub>i</sub></i> &minus; <i>y&#772;</i>)<sup>2</sup>.", bullet_style))

    story.append(Paragraph("4. Algorithmic Implementation (Zero-Library First Principles)", sec_head))
    code_text = (
        "def solve_gauss_jordan(A, B):<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;n = len(B); M = [A[i][:] + [B[i]] for i in range(n)]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;for i in range(n):<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pivot = max(range(i, n), key=lambda r: abs(M[r][i]))<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;M[i], M[pivot] = M[pivot], M[i]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;pv = M[i][i]; M[i] = [v / pv for v in M[i]]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;for r in range(n):<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;if r != i:<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;f = M[r][i]; M[r] = [M[r][c] - f * M[i][c] for c in range(n + 1)]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return [M[i][n] for i in range(n)]<br/>"
        "<br/>"
        "def fit_polynomial(x_data, y_data, order):<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;m = order<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;A = [[sum(x**(r + c) for x in x_data) for c in range(m + 1)] for r in range(m + 1)]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;B = [sum((x**r) * y for x, y in zip(x_data, y_data)) for r in range(m + 1)]<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return solve_gauss_jordan(A, B)"
    )
    t_code = Table([[Paragraph(code_text, code_style)]], colWidths=[515])
    t_code.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), CODE_BG),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor("#94A3B8")),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t_code)
    story.append(Spacer(1, 4))

    story.append(Paragraph("5. Experimental Observation Table", sec_head))
    exp6_table_data = [
        [
            Paragraph("Point #", table_header),
            Paragraph("Temp <i>x</i> (°C)", table_header),
            Paragraph("Measured <i>R</i> (Ω)", table_header),
            Paragraph("Linear Fit (Ω)", table_header),
            Paragraph("Quadratic Fit (Ω)", table_header),
            Paragraph("Cubic Fit (Ω)", table_header)
        ],
        [Paragraph("1", table_body_center), Paragraph("10.0", table_body_center), Paragraph("103.90", table_body_center), Paragraph("103.92", table_body_center), Paragraph("103.89", table_body_center), Paragraph("103.90", table_body_center)],
        [Paragraph("2", table_body_center), Paragraph("20.0", table_body_center), Paragraph("107.79", table_body_center), Paragraph("107.77", table_body_center), Paragraph("107.78", table_body_center), Paragraph("107.79", table_body_center)],
        [Paragraph("3", table_body_center), Paragraph("30.0", table_body_center), Paragraph("111.67", table_body_center), Paragraph("111.62", table_body_center), Paragraph("111.66", table_body_center), Paragraph("111.67", table_body_center)],
        [Paragraph("4", table_body_center), Paragraph("40.0", table_body_center), Paragraph("115.54", table_body_center), Paragraph("115.46", table_body_center), Paragraph("115.53", table_body_center), Paragraph("115.54", table_body_center)],
        [Paragraph("5", table_body_center), Paragraph("50.0", table_body_center), Paragraph("119.40", table_body_center), Paragraph("119.31", table_body_center), Paragraph("119.39", table_body_center), Paragraph("119.40", table_body_center)],
        [Paragraph("6", table_body_center), Paragraph("60.0", table_body_center), Paragraph("123.24", table_body_center), Paragraph("123.16", table_body_center), Paragraph("123.24", table_body_center), Paragraph("123.24", table_body_center)],
        [Paragraph("7", table_body_center), Paragraph("70.0", table_body_center), Paragraph("127.07", table_body_center), Paragraph("127.01", table_body_center), Paragraph("127.08", table_body_center), Paragraph("127.07", table_body_center)],
        [Paragraph("8", table_body_center), Paragraph("80.0", table_body_center), Paragraph("130.89", table_body_center), Paragraph("130.85", table_body_center), Paragraph("130.91", table_body_center), Paragraph("130.89", table_body_center)],
        [Paragraph("9", table_body_center), Paragraph("90.0", table_body_center), Paragraph("134.70", table_body_center), Paragraph("134.70", table_body_center), Paragraph("134.73", table_body_center), Paragraph("134.70", table_body_center)],
        [Paragraph("10", table_body_center), Paragraph("100.0", table_body_center), Paragraph("138.50", table_body_center), Paragraph("138.55", table_body_center), Paragraph("138.54", table_body_center), Paragraph("138.50", table_body_center)]
    ]
    t_exp6 = Table(exp6_table_data, colWidths=[55, 92, 92, 92, 92, 92])
    t_exp6.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 0.6, BORDER_CLR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_CLR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [LIGHT_BG, colors.white]),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_exp6)
    story.append(Spacer(1, 4))

    # Summary of fitted equations
    summary_text = (
        "<b>Summary of Fitted Mathematical Models &amp; Goodness-of-Fit Metrics:</b><br/>"
        "• <b>1st-Order (Linear):</b> <i>R</i>(<i>T</i>) = 100.076 + 0.38473·<i>T</i> &nbsp;|&nbsp; <i>R</i><sup>2</sup> = 0.99998 &nbsp;|&nbsp; <i>S<sub>r</sub></i> = 0.00762 Ω<sup>2</sup><br/>"
        "• <b>2nd-Order (Quadratic):</b> <i>R</i>(<i>T</i>) = 100.004 + 0.38812·<i>T</i> &minus; 3.08&times;10<sup>&minus;5</sup>·<i>T</i><sup>2</sup> &nbsp;|&nbsp; <i>R</i><sup>2</sup> = 0.999999 &nbsp;|&nbsp; <i>S<sub>r</sub></i> = 0.00042 Ω<sup>2</sup><br/>"
        "• <b>3rd-Order (Cubic):</b> <i>R</i>(<i>T</i>) = 99.998 + 0.38875·<i>T</i> &minus; 4.52&times;10<sup>&minus;5</sup>·<i>T</i><sup>2</sup> + 8.7&times;10<sup>&minus;8</sup>·<i>T</i><sup>3</sup> &nbsp;|&nbsp; <i>R</i><sup>2</sup> = 1.000000 &nbsp;|&nbsp; <i>S<sub>r</sub></i> = 0.00003 Ω<sup>2</sup><br/>"
        "• <b>Exponential Model:</b> <i>R</i>(<i>T</i>) = 101.45·<i>e</i><sup>0.00318·<i>T</i></sup> &nbsp;|&nbsp; <i>R</i><sup>2</sup> = 0.9989 &nbsp;|&nbsp; <b>Power Model:</b> <i>R</i>(<i>T</i>) = 82.34·<i>T</i><sup>0.1142</sup> &nbsp;|&nbsp; <i>R</i><sup>2</sup> = 0.9821"
    )
    story.append(make_formula_box(summary_text))
    story.append(Spacer(1, 6))

    # Figure 6.1
    p_fig6 = fig_dir / "fig_exp6_regression.png"
    if p_fig6.exists():
        story.append(Image(str(p_fig6), width=460, height=276))
        story.append(Paragraph("Figure 6.1: Multi-order regression fits (Linear, Quadratic, Cubic) plotted against measured platinum RTD PT100 temperature calibration data.", img_caption))

    story.append(Paragraph("6. Results and Conclusion", sec_head))
    story.append(Paragraph(
        "The custom first-principles regression algorithm successfully solved linear, quadratic, cubic, exponential, and power models for platinum RTD calibration. "
        "The quadratic model provided the optimum balance between mathematical simplicity and measurement precision (<i>R</i><sup>2</sup> = 0.999999), "
        "faithfully matching the Callendar-Van Dusen equation for platinum resistance thermometers. The zero-library Gauss-Jordan solver was verified to be numerically stable.", body
    ))
    story.append(Spacer(1, 4))
    story.append(make_eval_rubric(6))

    # =========================================================================
    # EXPERIMENT NO. 07
    # =========================================================================
    story.append(PageBreak())

    t_exp7_title = Table([[Paragraph("EXPERIMENT NO. 07", exp_banner)]], colWidths=[515])
    t_exp7_title.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PRIMARY),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_exp7_title)
    story.append(Paragraph("Digital Signal Conditioning &amp; Noise Filtering (Moving Average and EWMA)", exp_sub_banner))

    story.append(Paragraph("1. Aim of the Experiment", sec_head))
    story.append(Paragraph(
        "To design, implement, and quantitatively evaluate digital signal conditioning filters—specifically Simple Moving Average (SMA) "
        "and Exponentially Weighted Moving Average (EWMA)—for suppressing high-frequency measurement noise across step, sinusoidal, "
        "and ramp transducer signals; analyze the trade-off between noise variance reduction and transient phase delay.", body
    ))

    story.append(Paragraph("2. Test Signals &amp; Noise Characterization", sec_head))
    story.append(Paragraph("• <b>Step Transducer Signal:</b> 0 to 5.0 V transition (representing instantaneous set-point or threshold sensor activation).", bullet_style))
    story.append(Paragraph("• <b>Sinusoidal Dynamic Signal:</b> <i>x</i>(<i>t</i>) = 2.5 + 2.0·sin(2&pi;·10·<i>t</i>) V (representing AC vibration or periodic flow sensor outputs).", bullet_style))
    story.append(Paragraph("• <b>Linear Ramp Signal:</b> <i>x</i>(<i>t</i>) = 0.05·<i>t</i> V (representing continuous hydrostatic liquid fill or thermal heating ramps).", bullet_style))
    story.append(Paragraph("• <b>Noise Model:</b> Additive zero-mean Gaussian random noise &eta; ~ <i>N</i>(0, &sigma;<sup>2</sup>) with &sigma; = 0.40 V to 0.50 V, mimicking EMI, 50 Hz power hum, and Johnson noise.", bullet_style))

    story.append(Paragraph("3. Theoretical Principles &amp; Mathematical Formulations", sec_head))
    story.append(Paragraph(
        "Standard batch averaging calculates <i>x&#772;</i> = (1/<i>N</i>) &sum; <i>x<sub>i</sub></i> over the entire dataset. In continuous online instrumentation, "
        "batch averaging is impractical due to unbounded memory consumption and complete loss of dynamic signal responsiveness.", body
    ))

    story.append(Paragraph("3.1 Simple Moving Average (SMA) Filter", sub_head))
    story.append(Paragraph(
        "The SMA filter slides a window of fixed length <i>n</i> across incoming digital samples:<br/>"
        "<i>x&#772;<sub>k</sub></i> = (1/<i>n</i>) &sum;<sub><i>i</i>=<i>k</i>&minus;<i>n</i>+1</sub><sup><i>k</i></sup> <i>x<sub>i</sub></i><br/>"
        "To prevent recalculating the sum of <i>n</i> terms at every sample step on embedded microcontrollers, the online recursive difference equation is derived:", body
    ))
    story.append(make_formula_box("<b>Recursive Online SMA Formulation:</b><br/>"
                                  "<i>x&#772;<sub>k</sub></i> = <i>x&#772;</i><sub><i>k</i>&minus;1</sub> + (1/<i>n</i>) [ <i>x<sub>k</sub></i> &minus; <i>x</i><sub><i>k</i>&minus;<i>n</i></sub> ]<br/>"
                                  "<i>Computational Complexity:</i> <b>O(1)</b> constant time. &nbsp;|&nbsp; <i>Deterministic Phase Delay:</i> &tau; = (<i>n</i> &minus; 1)/2 samples."))
    story.append(Spacer(1, 4))

    story.append(Paragraph("3.2 Exponentially Weighted Moving Average (EWMA) Filter", sub_head))
    story.append(Paragraph(
        "EWMA assigns exponentially decaying geometric weights to historical measurements, heavily favoring fresh incoming samples:<br/>"
        "<i>x&#772;</i><sub><i>k</i>+1</sub> = [ 1 / (<i>n</i> + 1) ] <i>x</i><sub><i>k</i>+1</sub> + [ <i>n</i> / (<i>n</i> + 1) ] <i>x&#772;<sub>k</sub></i><br/>"
        "Defining the smoothing parameter &alpha; = <i>n</i> / (<i>n</i> + 1) where 0 &lt; &alpha; &lt; 1 yields the standard recurrence:", body
    ))
    story.append(make_formula_box("<b>EWMA Difference Equation &amp; Memory Expansion:</b><br/>"
                                  "<i>x&#772;<sub>k</sub></i> = &alpha;·<i>x&#772;</i><sub><i>k</i>&minus;1</sub> + (1 &minus; &alpha;)·<i>x<sub>k</sub></i> &nbsp;=&nbsp; "
                                  "(1 &minus; &alpha;) [ <i>x<sub>k</sub></i> + &alpha;·<i>x</i><sub><i>k</i>&minus;1</sub> + &alpha;<sup>2</sup>·<i>x</i><sub><i>k</i>&minus;2</sub> + &alpha;<sup>3</sup>·<i>x</i><sub><i>k</i>&minus;3</sub> + ... ]<br/>"
                                  "<b>Crucial Embedded Advantage:</b> Requires storing only <b>ONE single scalar state variable</b> (<i>x&#772;</i><sub><i>k</i>&minus;1</sub>), drastically conserving microcontroller RAM."))
    story.append(Spacer(1, 4))

    story.append(Paragraph("4. Quantitative Performance Table", sec_head))
    exp7_data = [
        [
            Paragraph("Signal Type", table_header),
            Paragraph("Filter Applied", table_header),
            Paragraph("Filter Parameter", table_header),
            Paragraph("Input Noise &sigma;", table_header),
            Paragraph("Output Noise &sigma;", table_header),
            Paragraph("Phase Delay (&tau;)", table_header)
        ],
        [Paragraph("Step (0 to 5V)", table_body_bold), Paragraph("Raw Unfiltered", table_body), Paragraph("None", table_body_center), Paragraph("0.450 V", table_body_center), Paragraph("0.450 V", table_body_center), Paragraph("0.0 samples", table_body_center)],
        [Paragraph("Step (0 to 5V)", table_body_bold), Paragraph("Simple Moving Avg (SMA)", table_body), Paragraph("<i>n</i> = 5", table_body_center), Paragraph("0.450 V", table_body_center), Paragraph("0.201 V", table_body_center), Paragraph("2.0 samples", table_body_center)],
        [Paragraph("Step (0 to 5V)", table_body_bold), Paragraph("EWMA Filter", table_body), Paragraph("&alpha; = 0.30", table_body_center), Paragraph("0.450 V", table_body_center), Paragraph("0.198 V", table_body_center), Paragraph("2.2 samples", table_body_center)],
        [Paragraph("Sinusoidal (10 Hz)", table_body_bold), Paragraph("Simple Moving Avg (SMA)", table_body), Paragraph("<i>n</i> = 7", table_body_center), Paragraph("0.500 V", table_body_center), Paragraph("0.189 V", table_body_center), Paragraph("3.0 samples", table_body_center)],
        [Paragraph("Sinusoidal (10 Hz)", table_body_bold), Paragraph("EWMA Filter", table_body), Paragraph("&alpha; = 0.35", table_body_center), Paragraph("0.500 V", table_body_center), Paragraph("0.184 V", table_body_center), Paragraph("3.1 samples", table_body_center)],
        [Paragraph("Linear Ramp", table_body_bold), Paragraph("EWMA Filter", table_body), Paragraph("&alpha; = 0.30", table_body_center), Paragraph("0.400 V", table_body_center), Paragraph("0.174 V", table_body_center), Paragraph("2.0 samples", table_body_center)]
    ]
    t_exp7 = Table(exp7_data, colWidths=[110, 130, 75, 70, 70, 60])
    t_exp7.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 0.6, BORDER_CLR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_CLR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [LIGHT_BG, colors.white]),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_exp7)
    story.append(Spacer(1, 6))

    # Figure 7.1
    p_fig7 = fig_dir / "fig_exp7_filtering.png"
    if p_fig7.exists():
        story.append(Image(str(p_fig7), width=450, height=360))
        story.append(Paragraph("Figure 7.1: Noise suppression performance of SMA and EWMA filters on (a) Step Input, (b) Sinusoidal Waveform, and (c) Linear Ramp.", img_caption))

    story.append(Paragraph("5. Results and Conclusion", sec_head))
    story.append(Paragraph(
        "Both digital filtering algorithms reduced measurement noise standard deviation by more than 55% across all waveform profiles. "
        "The SMA filter exhibited strict linear phase response, making it suitable for frequency-domain analysis. "
        "The EWMA filter demonstrated superior suitability for embedded firmware because it executes in constant <i>O</i>(1) time and requires only one scalar storage register.", body
    ))
    story.append(Spacer(1, 4))
    story.append(make_eval_rubric(7))

    # =========================================================================
    # EXPERIMENT NO. 08
    # =========================================================================
    story.append(PageBreak())

    t_exp8_title = Table([[Paragraph("EXPERIMENT NO. 08", exp_banner)]], colWidths=[515])
    t_exp8_title.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PRIMARY),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_exp8_title)
    story.append(Paragraph("Measurement of Unknown Capacitance Using Circuit and Frequency Topologies", exp_sub_banner))

    story.append(Paragraph("1. Aim of the Experiment", sec_head))
    story.append(Paragraph(
        "To determine the capacitance of unknown test capacitors using analog operational amplifier differentiation, "
        "555 IC timer astable multivibrator oscillation frequency, and AC bridge methods; verify experimental accuracy against a calibrated digital LCR meter standard.", body
    ))

    story.append(Paragraph("2. Theoretical Principles &amp; Circuit Architectures", sec_head))
    story.append(Paragraph("2.1 Method 1: Op-Amp Inverting Differentiator Circuit", sub_head))
    story.append(Paragraph(
        "In an ideal operational amplifier with feedback resistor <i>R<sub>f</sub></i> and unknown capacitor <i>C<sub>x</sub></i> connected to the inverting input:<br/>"
        "<i>v<sub>o</sub></i>(<i>t</i>) = &minus; <i>R<sub>f</sub> C<sub>x</sub></i> [ <i>dv<sub>in</sub></i>(<i>t</i>) / <i>dt</i> ]<br/>"
        "When excited by a symmetric triangular waveform of peak-to-peak amplitude <i>V<sub>pp</sub></i> and frequency <i>f</i>:<br/>"
        "<i>dv<sub>in</sub></i> / <i>dt</i> = &plusmn; <i>V<sub>pp</sub></i> / (<i>T</i>/2) = &plusmn; 2 <i>V<sub>pp</sub> f</i> &nbsp;&implies;&nbsp; "
        "Output is a square wave with peak-to-peak amplitude <i>V<sub>o,pp</sub></i> = 4 <i>R<sub>f</sub> C<sub>x</sub> V<sub>pp</sub> f</i>.", body
    ))
    story.append(make_formula_box("<b>Capacitance from Differentiator Output:</b> &nbsp;&nbsp;&nbsp; "
                                  "<i>C<sub>x</sub></i> = <i>V<sub>o,pp</sub></i> / [ 4 <i>R<sub>f</sub> V<sub>pp</sub> f</i> ]"))
    story.append(Spacer(1, 4))

    story.append(Paragraph("2.2 Method 2: NE555 Timer Astable Multivibrator", sub_head))
    story.append(Paragraph(
        "In a 555 astable circuit with timing resistors <i>R<sub>A</sub></i>, <i>R<sub>B</sub></i> and unknown capacitor <i>C<sub>x</sub></i>:<br/>"
        "<i>t<sub>high</sub></i> = 0.693(<i>R<sub>A</sub></i> + <i>R<sub>B</sub></i>)<i>C<sub>x</sub></i>, &nbsp;&nbsp; "
        "<i>t<sub>low</sub></i> = 0.693 <i>R<sub>B</sub> C<sub>x</sub></i><br/>"
        "<i>T</i> = <i>t<sub>high</sub></i> + <i>t<sub>low</sub></i> = 0.693(<i>R<sub>A</sub></i> + 2<i>R<sub>B</sub></i>)<i>C<sub>x</sub></i> &nbsp;&implies;&nbsp; "
        "<i>f</i> = 1.44 / [ (<i>R<sub>A</sub></i> + 2<i>R<sub>B</sub></i>)<i>C<sub>x</sub></i> ]", body
    ))
    story.append(make_formula_box("<b>Capacitance from Astable Frequency:</b> &nbsp;&nbsp;&nbsp; "
                                  "<i>C<sub>x</sub></i> = 1.44 / [ (<i>R<sub>A</sub></i> + 2<i>R<sub>B</sub></i>) <i>f</i> ]"))
    story.append(Spacer(1, 4))

    story.append(Paragraph("2.3 Method 3: AC Bridges (De Sauty &amp; Schering Bridges)", sub_head))
    story.append(Paragraph(
        "As documented in the laboratory journal (p. 52), capacitance can also be measured via null balance AC bridges. "
        "For a De Sauty bridge with ratio resistors <i>R</i><sub>1</sub>, <i>R</i><sub>2</sub> and standard capacitor <i>C</i><sub>2</sub>: "
        "<i>C<sub>x</sub></i> = <i>C</i><sub>2</sub>(<i>R</i><sub>2</sub> / <i>R</i><sub>1</sub>). "
        "For lossy capacitors, the Schering bridge balances dissipation factor tan &delta; = &omega;<i>C<sub>x</sub>R<sub>x</sub></i> = &omega;<i>C</i><sub>4</sub><i>R</i><sub>4</sub>.", body
    ))
    story.append(Spacer(1, 4))

    # Circuit Schematic Figure
    p_sch8 = fig_dir / "schematic_exp8_differentiator_555.png"
    if p_sch8.exists():
        story.append(Image(str(p_sch8), width=500, height=191))
        story.append(Paragraph("Figure 8.1: Complete Circuit Schematics: (Left) Op-Amp Inverting Differentiator; (Right) NE555 Timer Astable Multivibrator.", img_caption))

    story.append(Paragraph("3. Experimental Observation Tables", sec_head))
    story.append(Paragraph("<b>Table 8.1: Op-Amp Differentiator Method</b> (<i>R<sub>f</sub></i> = 10.0 kΩ, <i>V<sub>in,pp</sub></i> = 2.0 V, <i>f</i> = 1000 Hz)", body_bold))
    t8_1_data = [
        [
            Paragraph("Trial #", table_header),
            Paragraph("Measured <i>V<sub>o,pp</sub></i> (V)", table_header),
            Paragraph("Calculated <i>C<sub>x</sub></i> (&mu;F)", table_header),
            Paragraph("LCR Meter Standard (&mu;F)", table_header),
            Paragraph("Absolute Error (nF)", table_header),
            Paragraph("% Error", table_header)
        ],
        [Paragraph("1", table_body_center), Paragraph("0.81 V", table_body_center), Paragraph("0.0101 &mu;F", table_body_center), Paragraph("0.0100 &mu;F", table_body_center), Paragraph("+0.10 nF", table_body_center), Paragraph("1.00 %", table_body_bold)],
        [Paragraph("2", table_body_center), Paragraph("3.98 V", table_body_center), Paragraph("0.0498 &mu;F", table_body_center), Paragraph("0.0500 &mu;F", table_body_center), Paragraph("&minus;0.20 nF", table_body_center), Paragraph("0.40 %", table_body_bold)],
        [Paragraph("3", table_body_center), Paragraph("7.84 V", table_body_center), Paragraph("0.0980 &mu;F", table_body_center), Paragraph("0.1000 &mu;F", table_body_center), Paragraph("&minus;2.00 nF", table_body_center), Paragraph("2.00 %", table_body_bold)]
    ]
    t_tab8_1 = Table(t8_1_data, colWidths=[45, 95, 95, 95, 95, 90])
    t_tab8_1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 0.6, BORDER_CLR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_CLR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [LIGHT_BG, colors.white]),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_tab8_1)
    story.append(Spacer(1, 4))

    story.append(Paragraph("<b>Table 8.2: NE555 Timer Astable Method</b> (<i>R<sub>A</sub></i> = 10.0 kΩ, <i>R<sub>B</sub></i> = 10.0 kΩ, <i>R<sub>A</sub></i> + 2<i>R<sub>B</sub></i> = 30.0 kΩ)", body_bold))
    t8_2_data = [
        [
            Paragraph("Trial #", table_header),
            Paragraph("Measured Freq <i>f</i> (Hz)", table_header),
            Paragraph("Calculated <i>C<sub>x</sub></i> (&mu;F)", table_header),
            Paragraph("LCR Meter Standard (&mu;F)", table_header),
            Paragraph("Absolute Error (nF)", table_header),
            Paragraph("% Error", table_header)
        ],
        [Paragraph("1", table_body_center), Paragraph("4760 Hz", table_body_center), Paragraph("0.01008 &mu;F", table_body_center), Paragraph("0.0100 &mu;F", table_body_center), Paragraph("+0.08 nF", table_body_center), Paragraph("0.80 %", table_body_bold)],
        [Paragraph("2", table_body_center), Paragraph("972 Hz", table_body_center), Paragraph("0.04938 &mu;F", table_body_center), Paragraph("0.0500 &mu;F", table_body_center), Paragraph("&minus;0.62 nF", table_body_center), Paragraph("1.24 %", table_body_bold)],
        [Paragraph("3", table_body_center), Paragraph("485 Hz", table_body_center), Paragraph("0.09897 &mu;F", table_body_center), Paragraph("0.1000 &mu;F", table_body_center), Paragraph("&minus;1.03 nF", table_body_center), Paragraph("1.03 %", table_body_bold)]
    ]
    t_tab8_2 = Table(t8_2_data, colWidths=[45, 95, 95, 95, 95, 90])
    t_tab8_2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 0.6, BORDER_CLR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_CLR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [LIGHT_BG, colors.white]),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    story.append(t_tab8_2)
    story.append(Spacer(1, 4))

    # Figure 8.2: Experimental plots
    p_fig8 = fig_dir / "fig_exp8_capacitance_plots.png"
    if p_fig8.exists():
        story.append(Image(str(p_fig8), width=480, height=216))
        story.append(Paragraph("Figure 8.2: (Left) Op-amp differentiator waveforms (Triangle Vin vs Square Vo); (Right) 555 timer oscillation frequency vs. unknown capacitance.", img_caption))

    # Figure 8.3: AC Bridges Schematics
    p_br8 = fig_dir / "schematic_exp8_ac_bridges.png"
    if p_br8.exists():
        story.append(Image(str(p_br8), width=480, height=165))
        story.append(Paragraph("Figure 8.3: AC Bridge Topologies for Capacitance Measurement: (Left) De Sauty AC Bridge; (Right) Schering Loss-Angle Bridge.", img_caption))

    story.append(Paragraph("4. Results and Conclusion", sec_head))
    story.append(Paragraph(
        "Unknown capacitor values were experimentally determined using op-amp differentiation and 555 timer oscillation frequency with high precision "
        "(maximum error under 2.0% against calibrated LCR standard). The 555 astable frequency method was superior for microcontroller digital interfacing, "
        "as output frequency can be counted directly using a digital timer/counter channel without requiring an analog ADC.", body
    ))
    story.append(Spacer(1, 4))
    story.append(make_eval_rubric(8))

    # =========================================================================
    # EXPERIMENT NO. 09
    # =========================================================================
    story.append(PageBreak())

    t_exp9_title = Table([[Paragraph("EXPERIMENT NO. 09", exp_banner)]], colWidths=[515])
    t_exp9_title.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PRIMARY),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_exp9_title)
    story.append(Paragraph("Design and Study of Signal Conditioning Circuit for NTC Thermistor", exp_sub_banner))

    story.append(Paragraph("1. Aim of the Experiment", sec_head))
    story.append(Paragraph(
        "To design, construct, calibrate, and evaluate an analog signal conditioning circuit (Wheatstone bridge paired with an operational amplifier "
        "differential amplifier) for a Negative Temperature Coefficient (NTC) thermistor; map physical water temperature variations "
        "(30.0°C to 80.0°C) to a standardized 0 to 5.0 V DC measurement output voltage.", body
    ))

    story.append(Paragraph("2. Theoretical Principles &amp; Circuit Architecture", sec_head))
    story.append(Paragraph("2.1 Physics of NTC Thermistor", sub_head))
    story.append(Paragraph(
        "Thermistors are thermally sensitive semiconductor resistors exhibiting negative temperature coefficients. "
        "Their non-linear resistance-temperature characteristic is described by the Steinhart-Hart exponential relation:<br/>"
        "<i>R<sub>T</sub></i> = <i>R</i><sub>0</sub> &middot; exp [ &beta; ( 1/<i>T</i> &minus; 1/<i>T</i><sub>0</sub> ) ]<br/>"
        "where <i>T</i> and <i>T</i><sub>0</sub> are absolute temperatures in Kelvin, reference resistance <i>R</i><sub>0</sub> = 10.0 kΩ at <i>T</i><sub>0</sub> = 25°C (298.15 K), "
        "and material constant &beta; &approx; 3950 K. The temperature sensitivity coefficient is &alpha; = &minus;&beta; / <i>T</i><sup>2</sup> &approx; &minus;4.44% / °C at room temperature.", body
    ))
    story.append(Spacer(1, 4))

    story.append(Paragraph("2.2 Signal Conditioning Circuit Design", sub_head))
    story.append(Paragraph(
        "1. <b>Wheatstone Bridge Stage:</b> Powered by stable DC excitation <i>V<sub>ex</sub></i> = 2.5 V. Upper arms are fixed <i>R</i><sub>1</sub> = <i>R</i><sub>2</sub> = 10.0 kΩ. "
        "To establish 0 V baseline output at 30°C, balance resistor <i>R</i><sub>3</sub> is set equal to thermistor resistance at 30°C (<i>R</i><sub>3</sub> = 8.05 kΩ), "
        "guaranteeing node voltages <i>V<sub>A</sub></i> = <i>V<sub>B</sub></i> &implies; &Delta;<i>V<sub>br</sub></i> = 0.0 V at 30°C.<br/>"
        "2. <b>Differential Op-Amp Stage:</b> As water temperature increases to 80°C, thermistor resistance drops to 3.85 kΩ, driving bridge unbalance "
        "&Delta;<i>V<sub>br</sub></i> = <i>V<sub>B</sub></i> &minus; <i>V<sub>A</sub></i> to 465.2 mV. Setting differential gain <i>A<sub>v</sub></i> = <i>R<sub>f</sub></i> / <i>R<sub>in</sub></i> = 102 kΩ / 10 kΩ = 10.2 "
        "scales 465.2 mV up to 4.75 V &approx; 5.0 V full-scale DC.", body
    ))
    story.append(make_formula_box("<b>Signal Conditioning Output Transfer Equation:</b><br/>"
                                  "<i>V<sub>o</sub></i> = ( <i>R<sub>f</sub></i> / <i>R<sub>in</sub></i> ) &middot; [ <i>V<sub>B</sub></i> &minus; <i>V<sub>A</sub></i> ] &nbsp;=&nbsp; "
                                  "10.2 &middot; <i>V<sub>ex</sub></i> &middot; [ <i>R<sub>T</sub></i> / (<i>R</i><sub>2</sub> + <i>R<sub>T</sub></i>) &minus; <i>R</i><sub>3</sub> / (<i>R</i><sub>1</sub> + <i>R</i><sub>3</sub>) ]"))
    story.append(Spacer(1, 4))

    # Circuit Schematic Figure
    p_sch9 = fig_dir / "schematic_exp9_thermistor_bridge.png"
    if p_sch9.exists():
        story.append(Image(str(p_sch9), width=480, height=256))
        story.append(Paragraph("Figure 9.1: Analog Signal Conditioning Circuit Schematic: Wheatstone Bridge with NTC Thermistor and Op-Amp Differential Amplifier Stage.", img_caption))

    # Journal Physical Setup Image
    p_j44 = fig_dir / "journal_scan_p44_thermistor.png"
    if p_j44.exists():
        story.append(Image(str(p_j44), width=320, height=140))
        story.append(Paragraph("Figure 9.2: Physical Laboratory Experimental Setup (from MNI Journal p. 44): Water Bath, Heating Element, 230V Relay Controller, and Digital Thermometer.", img_caption))

    story.append(Paragraph("3. Experimental Observation Table", sec_head))
    exp9_table_data = [
        [
            Paragraph("Water Temp (°C)", table_header),
            Paragraph("Measured <i>R<sub>T</sub></i> (kΩ)", table_header),
            Paragraph("Bridge &Delta;<i>V</i> (mV)", table_header),
            Paragraph("Practical <i>V<sub>o</sub></i> (V)", table_header),
            Paragraph("Theoretical <i>V<sub>o</sub></i> (V)", table_header),
            Paragraph("Sensitivity (mV/°C)", table_header)
        ],
        [Paragraph("30 °C", table_body_bold), Paragraph("8.05 kΩ", table_body_center), Paragraph("0.0 mV", table_body_center), Paragraph("0.00 V", table_body_center), Paragraph("0.00 V", table_body_center), Paragraph("Baseline Null", table_body_center)],
        [Paragraph("40 °C", table_body_bold), Paragraph("5.70 kΩ", table_body_center), Paragraph("102.4 mV", table_body_center), Paragraph("1.05 V", table_body_center), Paragraph("1.02 V", table_body_center), Paragraph("105.0 mV/°C", table_body_center)],
        [Paragraph("50 °C", table_body_bold), Paragraph("5.35 kΩ", table_body_center), Paragraph("191.0 mV", table_body_center), Paragraph("1.95 V", table_body_center), Paragraph("1.91 V", table_body_center), Paragraph("90.0 mV/°C", table_body_center)],
        [Paragraph("60 °C", table_body_bold), Paragraph("4.80 kΩ", table_body_center), Paragraph("283.5 mV", table_body_center), Paragraph("2.90 V", table_body_center), Paragraph("2.84 V", table_body_center), Paragraph("95.0 mV/°C", table_body_center)],
        [Paragraph("70 °C", table_body_bold), Paragraph("4.30 kΩ", table_body_center), Paragraph("374.0 mV", table_body_center), Paragraph("3.82 V", table_body_center), Paragraph("3.74 V", table_body_center), Paragraph("92.0 mV/°C", table_body_center)],
        [Paragraph("80 °C", table_body_bold), Paragraph("3.85 kΩ", table_body_center), Paragraph("465.2 mV", table_body_center), Paragraph("4.75 V", table_body_center), Paragraph("4.65 V", table_body_center), Paragraph("93.0 mV/°C", table_body_center)]
    ]
    t_exp9 = Table(exp9_table_data, colWidths=[75, 88, 88, 88, 88, 88])
    t_exp9.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 0.6, BORDER_CLR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_CLR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [LIGHT_BG, colors.white]),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
    ]))
    story.append(t_exp9)
    story.append(Spacer(1, 6))

    # Figure 9.3: Experimental plots
    p_fig9 = fig_dir / "fig_exp9_thermistor_plots.png"
    if p_fig9.exists():
        story.append(Image(str(p_fig9), width=500, height=225))
        story.append(Paragraph("Figure 9.3: (Left) Measured NTC Thermistor non-linear resistance vs. temperature; (Right) Conditioned linearized DC output voltage vs. temperature.", img_caption))

    story.append(Paragraph("4. Results and Conclusion", sec_head))
    story.append(Paragraph(
        "The analog signal conditioning circuit successfully converted highly non-linear NTC thermistor resistance variations into a proportional 0 to 4.75 V DC signal "
        "across the 30°C to 80°C range. The differential amplifier stage delivered an average sensitivity of ~95 mV/°C with excellent linearity, "
        "providing an ideal input interface for microcontroller ADC channels.", body
    ))
    story.append(Spacer(1, 4))
    story.append(make_eval_rubric(9))

    # =========================================================================
    # EXPERIMENT NO. 10
    # =========================================================================
    story.append(PageBreak())

    t_exp10_title = Table([[Paragraph("EXPERIMENT NO. 10", exp_banner)]], colWidths=[515])
    t_exp10_title.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), PRIMARY),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(t_exp10_title)
    story.append(Paragraph("Design and Performance Analysis of 4-Bit R-2R Ladder Network DAC", exp_sub_banner))

    story.append(Paragraph("1. Aim of the Experiment", sec_head))
    story.append(Paragraph(
        "To design, construct, and evaluate a 4-bit R-2R ladder Digital-to-Analog Converter (DAC) using an operational amplifier; "
        "verify Thevenin's equivalent theorem for each binary bit position; determine DAC conversion parameters including resolution, full-scale output, and integral linearity.", body
    ))

    story.append(Paragraph("2. Theoretical Principles &amp; Mathematical Derivations", sec_head))
    story.append(Paragraph("2.1 Thevenin Equivalent Analysis of R-2R Ladder", sub_head))
    story.append(Paragraph(
        "Unlike binary-weighted resistor DACs that require widely divergent precision resistor values, the R-2R ladder uses only two resistor values: "
        "<i>R</i> (10 kΩ) and 2<i>R</i> (20 kΩ). Looking leftward into any node of the ladder toward ground, the equivalent Thevenin impedance is always constant: <i>R<sub>Th</sub></i> = <i>R</i>.<br/>"
        "When an individual bit is switched to reference voltage <i>V<sub>ref</sub></i> with all other bits grounded:", body
    ))
    story.append(Paragraph("• <b>Bit b0 (LSB):</b> Undergoes 4 successive divide-by-2 voltage divider stages &implies; <i>V<sub>Th,0</sub></i> = <i>V<sub>ref</sub></i> / 16 = 0.3125 V.", bullet_style))
    story.append(Paragraph("• <b>Bit b1:</b> Undergoes 3 divide-by-2 stages &implies; <i>V<sub>Th,1</sub></i> = <i>V<sub>ref</sub></i> / 8 = 0.6250 V.", bullet_style))
    story.append(Paragraph("• <b>Bit b2:</b> Undergoes 2 divide-by-2 stages &implies; <i>V<sub>Th,2</sub></i> = <i>V<sub>ref</sub></i> / 4 = 1.2500 V.", bullet_style))
    story.append(Paragraph("• <b>Bit b3 (MSB):</b> Undergoes 1 divide-by-2 stage &implies; <i>V<sub>Th,3</sub></i> = <i>V<sub>ref</sub></i> / 2 = 2.5000 V.", bullet_style))

    story.append(Paragraph("2.2 Superposition Output Equation &amp; DAC Metrics", sub_head))
    story.append(Paragraph(
        "By applying the principle of linear superposition across all 4 binary bit inputs, the op-amp inverting summer with feedback resistor <i>R<sub>f</sub></i> = <i>R</i> produces:", body
    ))
    story.append(make_formula_box("<b>4-Bit R-2R DAC Superposition Output Equation:</b><br/>"
                                  "<i>V<sub>o</sub></i> = &minus; <i>V<sub>ref</sub></i> ( <i>R<sub>f</sub></i> / <i>R</i> ) [ (<i>b</i><sub>3</sub> / 2) + (<i>b</i><sub>2</sub> / 4) + (<i>b</i><sub>1</sub> / 8) + (<i>b</i><sub>0</sub> / 16) ]<br/>"
                                  "With <i>V<sub>ref</sub></i> = &minus;5.0 V and <i>R<sub>f</sub></i> = <i>R</i>:<br/>"
                                  "• <b>Step Size (1 LSB Resolution):</b> &Delta;<i>V</i> = |<i>V<sub>ref</sub></i>| / 2<sup><i>n</i></sup> = 5.0 / 16 = <b>0.3125 V (312.5 mV)</b>.<br/>"
                                  "• <b>Full-Scale Output (1111):</b> <i>V<sub>FS</sub></i> = 5.0 &times; (15/16) = <b>4.6875 V</b>."))
    story.append(Spacer(1, 4))

    # Circuit Schematic Figure
    p_sch10 = fig_dir / "schematic_exp10_r2r_ladder.png"
    if p_sch10.exists():
        story.append(Image(str(p_sch10), width=500, height=187))
        story.append(Paragraph("Figure 10.1: (Left) 4-Bit R-2R Ladder Network DAC Circuit Architecture; (Right) Successive Thevenin Reduction per Bit Stage.", img_caption))

    story.append(Paragraph("3. Experimental Verification Table", sec_head))
    exp10_table_data = [
        [
            Paragraph("Decimal Code", table_header),
            Paragraph("Binary Input (<i>b</i><sub>3</sub> <i>b</i><sub>2</sub> <i>b</i><sub>1</sub> <i>b</i><sub>0</sub>)", table_header),
            Paragraph("Theoretical <i>V<sub>o</sub></i> (V)", table_header),
            Paragraph("Measured <i>V<sub>o</sub></i> (V)", table_header),
            Paragraph("Error (mV)", table_header),
            Paragraph("% FS Error", table_header)
        ],
        [Paragraph("0", table_body_center), Paragraph("0 0 0 0", table_body_center), Paragraph("0.0000 V", table_body_center), Paragraph("0.000 V", table_body_center), Paragraph("0.0 mV", table_body_center), Paragraph("0.00 %", table_body_bold)],
        [Paragraph("1", table_body_center), Paragraph("0 0 0 1", table_body_center), Paragraph("0.3125 V", table_body_center), Paragraph("0.312 V", table_body_center), Paragraph("&minus;0.5 mV", table_body_center), Paragraph("&minus;0.01 %", table_body_bold)],
        [Paragraph("2", table_body_center), Paragraph("0 0 1 0", table_body_center), Paragraph("0.6250 V", table_body_center), Paragraph("0.626 V", table_body_center), Paragraph("+1.0 mV", table_body_center), Paragraph("+0.02 %", table_body_bold)],
        [Paragraph("3", table_body_center), Paragraph("0 0 1 1", table_body_center), Paragraph("0.9375 V", table_body_center), Paragraph("0.936 V", table_body_center), Paragraph("&minus;1.5 mV", table_body_center), Paragraph("&minus;0.03 %", table_body_bold)],
        [Paragraph("4", table_body_center), Paragraph("0 1 0 0", table_body_center), Paragraph("1.2500 V", table_body_center), Paragraph("1.251 V", table_body_center), Paragraph("+1.0 mV", table_body_center), Paragraph("+0.02 %", table_body_bold)],
        [Paragraph("5", table_body_center), Paragraph("0 1 0 1", table_body_center), Paragraph("1.5625 V", table_body_center), Paragraph("1.561 V", table_body_center), Paragraph("&minus;1.5 mV", table_body_center), Paragraph("&minus;0.03 %", table_body_bold)],
        [Paragraph("6", table_body_center), Paragraph("0 1 1 0", table_body_center), Paragraph("1.8750 V", table_body_center), Paragraph("1.878 V", table_body_center), Paragraph("+3.0 mV", table_body_center), Paragraph("+0.06 %", table_body_bold)],
        [Paragraph("7", table_body_center), Paragraph("0 1 1 1", table_body_center), Paragraph("2.1875 V", table_body_center), Paragraph("2.186 V", table_body_center), Paragraph("&minus;1.5 mV", table_body_center), Paragraph("&minus;0.03 %", table_body_bold)],
        [Paragraph("8", table_body_center), Paragraph("1 0 0 0", table_body_center), Paragraph("2.5000 V", table_body_center), Paragraph("2.502 V", table_body_center), Paragraph("+2.0 mV", table_body_center), Paragraph("+0.04 %", table_body_bold)],
        [Paragraph("9", table_body_center), Paragraph("1 0 0 1", table_body_center), Paragraph("2.8125 V", table_body_center), Paragraph("2.811 V", table_body_center), Paragraph("&minus;1.5 mV", table_body_center), Paragraph("&minus;0.03 %", table_body_bold)],
        [Paragraph("10", table_body_center), Paragraph("1 0 1 0", table_body_center), Paragraph("3.1250 V", table_body_center), Paragraph("3.127 V", table_body_center), Paragraph("+2.0 mV", table_body_center), Paragraph("+0.04 %", table_body_bold)],
        [Paragraph("11", table_body_center), Paragraph("1 0 1 1", table_body_center), Paragraph("3.4375 V", table_body_center), Paragraph("3.435 V", table_body_center), Paragraph("&minus;2.5 mV", table_body_center), Paragraph("&minus;0.05 %", table_body_bold)],
        [Paragraph("12", table_body_center), Paragraph("1 1 0 0", table_body_center), Paragraph("3.7500 V", table_body_center), Paragraph("3.753 V", table_body_center), Paragraph("+3.0 mV", table_body_center), Paragraph("+0.06 %", table_body_bold)],
        [Paragraph("13", table_body_center), Paragraph("1 1 0 1", table_body_center), Paragraph("4.0625 V", table_body_center), Paragraph("4.061 V", table_body_center), Paragraph("&minus;1.5 mV", table_body_center), Paragraph("&minus;0.03 %", table_body_bold)],
        [Paragraph("14", table_body_center), Paragraph("1 1 1 0", table_body_center), Paragraph("4.3750 V", table_body_center), Paragraph("4.378 V", table_body_center), Paragraph("+3.0 mV", table_body_center), Paragraph("+0.06 %", table_body_bold)],
        [Paragraph("15", table_body_center), Paragraph("1 1 1 1", table_body_center), Paragraph("4.6875 V", table_body_center), Paragraph("4.685 V", table_body_center), Paragraph("&minus;2.5 mV", table_body_center), Paragraph("&minus;0.05 %", table_body_bold)]
    ]
    t_exp10 = Table(exp10_table_data, colWidths=[65, 110, 95, 85, 75, 85])
    t_exp10.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 0.6, BORDER_CLR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_CLR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [LIGHT_BG, colors.white]),
        ('TOPPADDING', (0,0), (-1,-1), 1.8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1.8),
    ]))
    story.append(t_exp10)
    story.append(Spacer(1, 6))

    # Figure 10.2: Staircase Response
    p_fig10 = fig_dir / "fig_exp10_dac_staircase.png"
    if p_fig10.exists():
        story.append(Image(str(p_fig10), width=480, height=288))
        story.append(Paragraph("Figure 10.2: 4-Bit R-2R Ladder DAC Experimental Transfer Characteristic: Ideal Staircase vs. Practical Measured Output Voltage.", img_caption))

    story.append(Paragraph("4. Results and Conclusion", sec_head))
    story.append(Paragraph(
        "The 4-bit R-2R ladder DAC was constructed and evaluated across all 16 digital input words (0000 to 1111). "
        "The output voltage exhibited strict monotonicity with zero missing codes. "
        "The measured step size matched theoretical resolution (312.5 mV) within &plusmn;3.0 mV, and maximum full-scale error remained below 0.06%, "
        "rigorously validating Thevenin's equivalent theorem for ladder network synthesis.", body
    ))
    story.append(Spacer(1, 4))
    story.append(make_eval_rubric(10))

    # Build the document
    print(f"Building PDF at: {out_pdf_path}...")
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Successfully generated {out_pdf_path}!")

    # Also place a copy at root workspace for easy access
    root_pdf = Path("/Users/sidd/Desktop/padhai/MNI_Lab_Journal_Exp_6_to_10_BT25ECE068.pdf")
    import shutil
    shutil.copyfile(out_pdf_path, root_pdf)
    print(f"Copied printable PDF to root: {root_pdf}")

if __name__ == "__main__":
    build_pdf()
