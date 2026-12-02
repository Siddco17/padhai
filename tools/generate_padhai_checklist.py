#!/usr/bin/env python3
"""
Generate a comprehensive, professional Excel study checklist for VNIT ECE Sem 3 (NEP 2025).
Produces: Padhai_Sem3_Topicwise_Checklist.xlsx
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__)))

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule

from checklist_data import SUBJECTS_DATA, LABS_DATA

OUTPUT_PATH = "Padhai_Sem3_Topicwise_Checklist.xlsx"

# -------------------------------------------------------------
# Color Palette & Styles (Executive Navy / Modern Professional)
# -------------------------------------------------------------
NAVY_PRIMARY    = "1B365D"  # Deep Navy
NAVY_LIGHT      = "2C4F7C"  # Lighter Slate Navy
NAVY_DARK       = "0F2038"  # Darkest Navy
ACCENT_BLUE     = "2563EB"  # Bright Blue Accent
SLATE_HEADER    = "1E293B"  # Charcoal / Slate Header
WHITE           = "FFFFFF"

# Unit Header Fills
FILL_UNIT_HDR   = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
FONT_UNIT_HDR   = Font(name="Calibri", size=11, bold=True, color="0F172A")

# Table Header
FILL_TH         = PatternFill(start_color=SLATE_HEADER, end_color=SLATE_HEADER, fill_type="solid")
FONT_TH         = Font(name="Calibri", size=10, bold=True, color=WHITE)

# Master Title
FILL_BANNER     = PatternFill(start_color=NAVY_PRIMARY, end_color=NAVY_PRIMARY, fill_type="solid")
FONT_BANNER     = Font(name="Calibri", size=15, bold=True, color=WHITE)
FONT_SUBBANNER  = Font(name="Calibri", size=9, italic=True, color="E2E8F0")

# KPI Summary Card Styles
FILL_KPI_BG     = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
FONT_KPI_NUM    = Font(name="Calibri", size=18, bold=True, color=NAVY_PRIMARY)
FONT_KPI_LABEL  = Font(name="Calibri", size=9, bold=True, color="64748B")

# Status Fills & Fonts
FILL_MASTERED   = PatternFill(start_color="DCFCE7", end_color="DCFCE7", fill_type="solid")
FONT_MASTERED   = Font(name="Calibri", size=10, bold=True, color="166534")

FILL_PROGRESS   = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
FONT_PROGRESS   = Font(name="Calibri", size=10, bold=True, color="92400E")

FILL_NOTSTARTED = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
FONT_NOTSTARTED = Font(name="Calibri", size=10, color="475569")

# Priority Fills & Fonts
FILL_PRIO_HIGH  = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid")
FONT_PRIO_HIGH  = Font(name="Calibri", size=10, bold=True, color="991B1B")

FILL_PRIO_MED   = PatternFill(start_color="FFEDD5", end_color="FFEDD5", fill_type="solid")
FONT_PRIO_MED   = Font(name="Calibri", size=10, color="9A3412")

FILL_PRIO_LOW   = PatternFill(start_color="E0F2FE", end_color="E0F2FE", fill_type="solid")
FONT_PRIO_LOW   = Font(name="Calibri", size=10, color="075985")

# Zebra Rows
FILL_ZEBRA_ODD  = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
FILL_ZEBRA_EVEN = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")

# Borders
THIN_GRAY   = Side(border_style="thin", color="CBD5E1")
MEDIUM_NAVY = Side(border_style="medium", color=NAVY_PRIMARY)
DOUBLE_NAVY = Side(border_style="double", color=NAVY_PRIMARY)

BORDER_CELL   = Border(left=THIN_GRAY, right=THIN_GRAY, top=THIN_GRAY, bottom=THIN_GRAY)
BORDER_TOP    = Border(top=MEDIUM_NAVY, bottom=THIN_GRAY, left=THIN_GRAY, right=THIN_GRAY)
BORDER_HEADER = Border(left=THIN_GRAY, right=THIN_GRAY, top=MEDIUM_NAVY, bottom=MEDIUM_NAVY)
BORDER_KPI    = Border(left=THIN_GRAY, right=THIN_GRAY, top=THIN_GRAY, bottom=THIN_GRAY)
UNIT_BORDER   = Border(left=THIN_GRAY, right=THIN_GRAY, top=MEDIUM_NAVY, bottom=MEDIUM_NAVY)

# Fonts
FONT_REGULAR    = Font(name="Calibri", size=10, color="0F172A")
FONT_BOLD       = Font(name="Calibri", size=10, bold=True, color="0F172A")
FONT_MUTED      = Font(name="Calibri", size=9, italic=True, color="64748B")
FONT_SECTION_HDR= Font(name="Calibri", size=12, bold=True, color=NAVY_PRIMARY)
FONT_LINK       = Font(name="Calibri", size=10, bold=True, color="1D4ED8", underline="single")
FONT_BACK_LINK  = Font(name="Calibri", size=9, bold=True, color="FFFFFF", underline="single")

# Alignments
ALIGN_LEFT      = Alignment(horizontal="left", vertical="center")
ALIGN_CENTER    = Alignment(horizontal="center", vertical="center")
ALIGN_RIGHT     = Alignment(horizontal="right", vertical="center")
ALIGN_WRAP_LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)

# -------------------------------------------------------------
# Data Validations Setup
# -------------------------------------------------------------
def create_validations():
    dv_status = DataValidation(
        type="list",
        formula1='"Not Started,In Progress,Mastered"',
        allow_blank=True
    )
    dv_status.error = 'Select: Not Started, In Progress, or Mastered'
    dv_status.errorTitle = 'Invalid Status'

    dv_priority = DataValidation(
        type="list",
        formula1='"High,Medium,Low"',
        allow_blank=True
    )

    dv_conf = DataValidation(
        type="list",
        formula1='"⭐⭐⭐ High,⭐⭐ Medium,⭐ Low"',
        allow_blank=True
    )

    dv_rev = DataValidation(
        type="list",
        formula1='"0,1,2,3+"',
        allow_blank=True
    )

    dv_lab_status = DataValidation(
        type="list",
        formula1='"Not Started,In Progress,Completed"',
        allow_blank=True
    )

    dv_lab_viva = DataValidation(
        type="list",
        formula1='"Unprepared,Reviewed,Ready"',
        allow_blank=True
    )

    dv_lab_signed = DataValidation(
        type="list",
        formula1='"Pending,Approved"',
        allow_blank=True
    )

    return dv_status, dv_priority, dv_conf, dv_rev, dv_lab_status, dv_lab_viva, dv_lab_signed

def apply_conditional_formatting(ws, status_col_letter, priority_col_letter, start_row, end_row):
    status_range = f"{status_col_letter}{start_row}:{status_col_letter}{end_row}"
    prio_range   = f"{priority_col_letter}{start_row}:{priority_col_letter}{end_row}"

    ws.conditional_formatting.add(
        status_range,
        CellIsRule(operator="equal", formula=['"Mastered"'], fill=FILL_MASTERED, font=FONT_MASTERED)
    )
    ws.conditional_formatting.add(
        status_range,
        CellIsRule(operator="equal", formula=['"In Progress"'], fill=FILL_PROGRESS, font=FONT_PROGRESS)
    )
    ws.conditional_formatting.add(
        status_range,
        CellIsRule(operator="equal", formula=['"Not Started"'], fill=FILL_NOTSTARTED, font=FONT_NOTSTARTED)
    )

    ws.conditional_formatting.add(
        prio_range,
        CellIsRule(operator="equal", formula=['"High"'], fill=FILL_PRIO_HIGH, font=FONT_PRIO_HIGH)
    )
    ws.conditional_formatting.add(
        prio_range,
        CellIsRule(operator="equal", formula=['"Medium"'], fill=FILL_PRIO_MED, font=FONT_PRIO_MED)
    )
    ws.conditional_formatting.add(
        prio_range,
        CellIsRule(operator="equal", formula=['"Low"'], fill=FILL_PRIO_LOW, font=FONT_PRIO_LOW)
    )


# -------------------------------------------------------------
# 1. BUILD DASHBOARD TAB
# -------------------------------------------------------------
def build_dashboard(wb):
    ws = wb.active
    ws.title = "📊 Dashboard"
    ws.views.sheetView[0].showGridLines = True

    # Title Banner
    ws.merge_cells("A1:L1")
    title_cell = ws["A1"]
    title_cell.value = "  VNIT ECE — 3RD SEMESTER STUDY TRACKER & TOPIC CHECKLIST"
    title_cell.fill = FILL_BANNER
    title_cell.font = FONT_BANNER
    title_cell.alignment = ALIGN_LEFT
    ws.row_dimensions[1].height = 38

    ws.merge_cells("A2:L2")
    sub_cell = ws["A2"]
    sub_cell.value = "  NEP 2025 • Total 28 Credits • Target SGPA: ≥ 7.20 (Safe Zone: ~7.40 – 7.75) • Time Horizon: Winter 2026 End-Sem"
    sub_cell.fill = PatternFill(start_color=NAVY_LIGHT, end_color=NAVY_LIGHT, fill_type="solid")
    sub_cell.font = FONT_SUBBANNER
    sub_cell.alignment = ALIGN_LEFT
    ws.row_dimensions[2].height = 22

    # KPI Summary Cards Block (Rows 4-6)
    # They point directly to the Subject Table Summary Row (Row 17)
    kpis = [
        ("TOTAL TOPICS", "=F17", "Total micro-topics across 7 subjects", "B", "C"),
        ("MASTERED", "=G17", "Fully revised & mastered", "D", "E"),
        ("IN PROGRESS", "=H17", "Currently studying / solving", "F", "G"),
        ("NOT STARTED", "=I17", "Pending first study pass", "H", "I"),
        ("OVERALL COMPLETION", "=J17", "Total syllabus mastery rate", "J", "K")
    ]

    for label, formula, desc, col1, col2 in kpis:
        ws.merge_cells(f"{col1}4:{col2}4")
        lbl_cell = ws[f"{col1}4"]
        lbl_cell.value = label
        lbl_cell.font = FONT_KPI_LABEL
        lbl_cell.alignment = ALIGN_CENTER
        lbl_cell.fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")

        ws.merge_cells(f"{col1}5:{col2}5")
        num_cell = ws[f"{col1}5"]
        num_cell.value = formula
        num_cell.font = FONT_KPI_NUM
        num_cell.alignment = ALIGN_CENTER
        num_cell.fill = FILL_KPI_BG
        if "COMPLETION" in label:
            num_cell.number_format = "0.0%"
            num_cell.font = Font(name="Calibri", size=18, bold=True, color="166534")

        ws.merge_cells(f"{col1}6:{col2}6")
        desc_cell = ws[f"{col1}6"]
        desc_cell.value = desc
        desc_cell.font = FONT_MUTED
        desc_cell.alignment = ALIGN_CENTER
        desc_cell.fill = FILL_KPI_BG

        for r in range(4, 7):
            for c in [openpyxl.utils.column_index_from_string(col1), openpyxl.utils.column_index_from_string(col2)]:
                cell = ws.cell(row=r, column=c)
                cell.border = BORDER_CELL

    ws.row_dimensions[4].height = 20
    ws.row_dimensions[5].height = 36
    ws.row_dimensions[6].height = 18

    # Section 1 Header: Subject-Wise Progress Summary Table
    ws.cell(row=8, column=1).value = "SUBJECT-WISE BREAKDOWN & TARGET MATRIX"
    ws.cell(row=8, column=1).font = FONT_SECTION_HDR
    ws.row_dimensions[8].height = 26

    table_headers = [
        ("#", 4),
        ("Subject Name (Click to Open Sheet)", 34),
        ("Code", 10),
        ("Credits", 14),
        ("Category", 26),
        ("Total Topics", 12),
        ("Mastered", 11),
        ("In Progress", 12),
        ("Not Started", 12),
        ("Progress %", 14),
        ("Target Endsem", 16),
        ("Strategic Role & Focus", 40)
    ]

    for col_idx, (th_text, _) in enumerate(table_headers, start=1):
        cell = ws.cell(row=9, column=col_idx, value=th_text)
        cell.fill = FILL_TH
        cell.font = FONT_TH
        cell.alignment = ALIGN_CENTER if col_idx not in [2, 5, 12] else ALIGN_LEFT
        cell.border = BORDER_HEADER
    ws.row_dimensions[9].height = 28

    # Populate Subjects Rows in Dashboard
    start_row = 10
    for idx, s in enumerate(SUBJECTS_DATA, start=1):
        r = start_row + idx - 1
        ws.row_dimensions[r].height = 24
        bg_fill = FILL_ZEBRA_EVEN if idx % 2 == 0 else FILL_ZEBRA_ODD

        ws.cell(row=r, column=1, value=idx).alignment = ALIGN_CENTER

        # Interactive hyperlink to the subject's dedicated tab
        sheet = s["sheet_name"]
        subj_cell = ws.cell(row=r, column=2, value=s["name"])
        subj_cell.alignment = ALIGN_LEFT
        subj_cell.font = FONT_LINK
        subj_cell.hyperlink = f"#'{sheet}'!A1"

        ws.cell(row=r, column=3, value=s["code"]).alignment = ALIGN_CENTER
        ws.cell(row=r, column=4, value=s["credits"]).alignment = ALIGN_CENTER
        ws.cell(row=r, column=5, value=s["category"]).alignment = ALIGN_LEFT

        # Formulas referencing each subject sheet
        total_f   = f"=COUNTA('{sheet}'!C7:C200)"
        mast_f    = f"=COUNTIF('{sheet}'!E7:E200, \"Mastered\")"
        prog_f    = f"=COUNTIF('{sheet}'!E7:E200, \"In Progress\")"
        not_f     = f"=COUNTIF('{sheet}'!E7:E200, \"Not Started\")"
        pct_f     = f"=IF(F{r}>0, G{r}/F{r}, 0)"

        c_tot = ws.cell(row=r, column=6, value=total_f)
        c_tot.alignment = ALIGN_CENTER
        c_tot.font = FONT_BOLD

        c_mast = ws.cell(row=r, column=7, value=mast_f)
        c_mast.alignment = ALIGN_CENTER
        c_mast.font = FONT_MASTERED

        c_prog = ws.cell(row=r, column=8, value=prog_f)
        c_prog.alignment = ALIGN_CENTER
        c_prog.font = FONT_PROGRESS

        c_not = ws.cell(row=r, column=9, value=not_f)
        c_not.alignment = ALIGN_CENTER
        c_not.font = FONT_NOTSTARTED

        c_pct = ws.cell(row=r, column=10, value=pct_f)
        c_pct.alignment = ALIGN_CENTER
        c_pct.number_format = "0.0%"
        c_pct.font = FONT_BOLD

        ws.cell(row=r, column=11, value=s["endsem_target"]).alignment = ALIGN_CENTER
        ws.cell(row=r, column=12, value=s["strategy"]).alignment = ALIGN_LEFT

        for c in range(1, 13):
            cell = ws.cell(row=r, column=c)
            cell.border = BORDER_CELL
            if cell.fill == PatternFill():
                cell.fill = bg_fill

    # Total Summary Row 17
    summary_row = start_row + len(SUBJECTS_DATA)
    ws.row_dimensions[summary_row].height = 26
    ws.cell(row=summary_row, column=1, value="").border = BORDER_HEADER
    ws.cell(row=summary_row, column=2, value="TOTAL CURRICULUM").alignment = ALIGN_LEFT
    ws.cell(row=summary_row, column=3, value="7 Courses").alignment = ALIGN_CENTER
    ws.cell(row=summary_row, column=4, value="28 Credits").alignment = ALIGN_CENTER
    ws.cell(row=summary_row, column=5, value="Complete Sem 3 Suite").alignment = ALIGN_LEFT

    ws.cell(row=summary_row, column=6, value=f"=SUM(F{start_row}:F{summary_row-1})").alignment = ALIGN_CENTER
    ws.cell(row=summary_row, column=7, value=f"=SUM(G{start_row}:G{summary_row-1})").alignment = ALIGN_CENTER
    ws.cell(row=summary_row, column=8, value=f"=SUM(H{start_row}:H{summary_row-1})").alignment = ALIGN_CENTER
    ws.cell(row=summary_row, column=9, value=f"=SUM(I{start_row}:I{summary_row-1})").alignment = ALIGN_CENTER
    ws.cell(row=summary_row, column=10, value=f"=IF(F{summary_row}>0, G{summary_row}/F{summary_row}, 0)").alignment = ALIGN_CENTER
    ws.cell(row=summary_row, column=10).number_format = "0.0%"

    ws.cell(row=summary_row, column=11, value="Target SGPA ≥ 7.2").alignment = ALIGN_CENTER
    ws.cell(row=summary_row, column=12, value="Labs full marks (floor) + DCHD protected (anchor)").alignment = ALIGN_LEFT

    for c in range(1, 13):
        cell = ws.cell(row=summary_row, column=c)
        cell.fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")
        cell.font = FONT_BOLD
        cell.border = Border(top=MEDIUM_NAVY, bottom=DOUBLE_NAVY, left=THIN_GRAY, right=THIN_GRAY)

    # Strategy & Inviolable Rules Box
    info_start = summary_row + 2
    ws.cell(row=info_start, column=1, value="ACADEMIC RECOVERY STRATEGY & OPERATING PROTOCOL").font = FONT_SECTION_HDR
    ws.row_dimensions[info_start].height = 24

    guidelines = [
        ("Rule 1: Labs and Internals are the Absolute Floor", "On P-type lab components (DCHD 2 cr, FoML 25%, MNI 1 cr, ACD 1 cr, SnS 1 cr), secure near-maximum marks. A lost lab mark hurts twice because it requires zero exam-day luck."),
        ("Rule 2: DCHD Cannot Slip (The 5-Credit Anchor)", "At 5 credits, DCHD has the weight of nearly two ordinary courses. An AB (9) in DCHD creates a 45 grade-point buffer that absorbs lower scores in MNI or ACD."),
        ("Rule 3: Repair Order for Post-Midsem Deficits", "MNI (4/30) and ACD (9/30) are the critical rescue subjects. Redo seen midsem problems first, master core formulas, then attack Sadiku/Bentley standard end-sem numericals."),
        ("Rule 4: Daily Sustainable Operating Rhythm", "Alarm at 07:00 (never miss 8 AM lectures in LA, FoML, MNI). Dedicate 17:00-18:15 to lab backlogs/tutorials, and 20:30-22:00 to core PYQ drills. Sleep by 00:30."),
        ("How to Use This Spreadsheet", "1) Pick your active subject tab below. 2) Update Status ('In Progress' or 'Mastered'). 3) The subject progress bar, master checklist, and dashboard update in real-time!")
    ]

    for g_idx, (g_title, g_desc) in enumerate(guidelines, start=info_start+1):
        ws.row_dimensions[g_idx].height = 22
        ws.cell(row=g_idx, column=1, value="•").alignment = ALIGN_CENTER
        ws.cell(row=g_idx, column=1).font = FONT_BOLD

        c_title = ws.cell(row=g_idx, column=2, value=g_title)
        c_title.font = Font(name="Calibri", size=10, bold=True, color=NAVY_PRIMARY)

        ws.merge_cells(f"C{g_idx}:L{g_idx}")
        c_desc = ws.cell(row=g_idx, column=3, value=g_desc)
        c_desc.font = FONT_REGULAR
        c_desc.alignment = ALIGN_LEFT

        for c in range(1, 13):
            ws.cell(row=g_idx, column=c).border = Border(bottom=THIN_GRAY)

    # Set column widths
    for col_idx, (_, w) in enumerate(table_headers, start=1):
        col_letter = get_column_letter(col_idx)
        ws.column_dimensions[col_letter].width = w


# -------------------------------------------------------------
# 2. BUILD SUBJECT-SPECIFIC DEDICATED TABS
# -------------------------------------------------------------
def build_subject_tab(wb, s, validations):
    dv_status, dv_priority, dv_conf, dv_rev, _, _, _ = validations

    ws = wb.create_sheet(title=s["sheet_name"])
    ws.views.sheetView[0].showGridLines = True

    # Subject Header Banner (Row 1-2)
    ws.merge_cells("A1:H1")
    title_cell = ws["A1"]
    title_cell.value = f"  {s['full_name'].upper()} [{s['code']}]"
    title_cell.fill = FILL_BANNER
    title_cell.font = FONT_BANNER
    ws.row_dimensions[1].height = 36

    # Return to Dashboard Button in I1:J1
    ws.merge_cells("I1:J1")
    back_cell = ws["I1"]
    back_cell.value = "⮌ Back to Dashboard"
    back_cell.fill = PatternFill(start_color=NAVY_DARK, end_color=NAVY_DARK, fill_type="solid")
    back_cell.font = FONT_BACK_LINK
    back_cell.alignment = ALIGN_CENTER
    back_cell.hyperlink = "#'📊 Dashboard'!A1"

    ws.merge_cells("A2:J2")
    sub_cell = ws["A2"]
    sub_cell.value = f"  {s['credits']} • Books: {s['books']} • Endsem Target: {s['endsem_target']}"
    sub_cell.fill = PatternFill(start_color=NAVY_LIGHT, end_color=NAVY_LIGHT, fill_type="solid")
    sub_cell.font = FONT_SUBBANNER
    ws.row_dimensions[2].height = 22

    # Subject Progress Summary Bar (Row 4)
    ws.merge_cells("A4:B4")
    ws["A4"] = "SUBJECT PROGRESS:"
    ws["A4"].font = FONT_BOLD
    ws["A4"].alignment = ALIGN_CENTER
    ws["A4"].fill = PatternFill(start_color="E2E8F0", end_color="E2E8F0", fill_type="solid")

    ws["C4"] = "Total:"
    ws["C4"].font = FONT_MUTED
    ws["C4"].alignment = ALIGN_RIGHT
    ws["D4"] = "=COUNTA(C7:C200)"
    ws["D4"].font = FONT_BOLD
    ws["D4"].alignment = ALIGN_LEFT

    ws["E4"] = "Mastered:"
    ws["E4"].font = FONT_MUTED
    ws["E4"].alignment = ALIGN_RIGHT
    ws["F4"] = '=COUNTIF(E7:E200, "Mastered")'
    ws["F4"].font = FONT_MASTERED
    ws["F4"].alignment = ALIGN_LEFT

    ws["G4"] = "In Progress:"
    ws["G4"].font = FONT_MUTED
    ws["G4"].alignment = ALIGN_RIGHT
    ws["H4"] = '=COUNTIF(E7:E200, "In Progress")'
    ws["H4"].font = FONT_PROGRESS
    ws["H4"].alignment = ALIGN_LEFT

    ws["I4"] = "Coverage:"
    ws["I4"].font = FONT_MUTED
    ws["I4"].alignment = ALIGN_RIGHT
    ws["J4"] = '=IF(D4>0, F4/D4, 0)'
    ws["J4"].font = Font(name="Calibri", size=11, bold=True, color="166534")
    ws["J4"].alignment = ALIGN_LEFT
    ws["J4"].number_format = "0.0%"

    for c in range(1, 11):
        ws.cell(row=4, column=c).border = Border(top=THIN_GRAY, bottom=THIN_GRAY)
    ws.row_dimensions[4].height = 24

    # Table Headers on Row 6
    headers = [
        ("ID", 10),
        ("Unit", 9),
        ("Granular Subtopic / Concept", 60),
        ("Type", 18),
        ("Status", 14),
        ("Priority", 12),
        ("Confidence", 15),
        ("Revs", 8),
        ("Date Done", 12),
        ("Key Reference / Formula / Notes", 36)
    ]

    for col_idx, (h_text, _) in enumerate(headers, start=1):
        cell = ws.cell(row=6, column=col_idx, value=h_text)
        cell.fill = FILL_TH
        cell.font = FONT_TH
        cell.alignment = ALIGN_CENTER if col_idx not in [3, 10] else ALIGN_LEFT
        cell.border = BORDER_HEADER
    ws.row_dimensions[6].height = 28

    # Add validations
    ws.add_data_validation(dv_status)
    ws.add_data_validation(dv_priority)
    ws.add_data_validation(dv_conf)
    ws.add_data_validation(dv_rev)

    # Populate Units & Topics
    current_row = 7
    topic_num = 1
    prefix = s["prefix"]
    row_map = [] # stores (topic_idx, subject_row)

    for u in s["units"]:
        u_id = u["unit_id"]
        u_name = u["unit_name"]

        # Unit Banner Row
        ws.merge_cells(f"A{current_row}:J{current_row}")
        u_cell = ws[f"A{current_row}"]
        u_cell.value = f"  📁 {u_id.upper()}: {u_name.upper()}"
        u_cell.fill = FILL_UNIT_HDR
        u_cell.font = FONT_UNIT_HDR
        u_cell.alignment = ALIGN_LEFT
        ws.row_dimensions[current_row].height = 26
        for c in range(1, 11):
            ws.cell(row=current_row, column=c).border = UNIT_BORDER

        current_row += 1

        for t_title, t_type, t_prio, t_notes in u["topics"]:
            r = current_row
            ws.row_dimensions[r].height = 22
            bg_fill = FILL_ZEBRA_EVEN if topic_num % 2 == 0 else FILL_ZEBRA_ODD

            # ID
            ws.cell(row=r, column=1, value=f"{prefix}-{topic_num:02d}").alignment = ALIGN_CENTER
            # Unit
            ws.cell(row=r, column=2, value=u_id).alignment = ALIGN_CENTER
            # Granular Topic
            ws.cell(row=r, column=3, value=t_title).alignment = ALIGN_LEFT
            # Type
            ws.cell(row=r, column=4, value=t_type).alignment = ALIGN_CENTER

            # Status
            cell_status = ws.cell(row=r, column=5, value="Not Started")
            cell_status.alignment = ALIGN_CENTER
            dv_status.add(cell_status)

            # Priority
            cell_prio = ws.cell(row=r, column=6, value=t_prio)
            cell_prio.alignment = ALIGN_CENTER
            dv_priority.add(cell_prio)

            # Confidence
            cell_conf = ws.cell(row=r, column=7, value="")
            cell_conf.alignment = ALIGN_CENTER
            dv_conf.add(cell_conf)

            # Revisions
            cell_rev = ws.cell(row=r, column=8, value=0)
            cell_rev.alignment = ALIGN_CENTER
            dv_rev.add(cell_rev)

            # Date Done
            ws.cell(row=r, column=9, value="").alignment = ALIGN_CENTER

            # Notes
            ws.cell(row=r, column=10, value=t_notes).alignment = ALIGN_LEFT

            for c in range(1, 11):
                cell = ws.cell(row=r, column=c)
                cell.font = FONT_REGULAR
                cell.border = BORDER_CELL
                cell.fill = bg_fill

            row_map.append((topic_num, r))
            topic_num += 1
            current_row += 1

    last_row = current_row - 1

    # Freeze panes at row 7
    ws.freeze_panes = "A7"

    # Set column widths
    for col_idx, (_, w) in enumerate(headers, start=1):
        col_letter = get_column_letter(col_idx)
        ws.column_dimensions[col_letter].width = w

    # Apply conditional formatting
    apply_conditional_formatting(ws, "E", "F", 7, last_row)

    return row_map


# -------------------------------------------------------------
# 3. BUILD MASTER CHECKLIST TAB (WITH DYNAMIC FORMULA LINKS)
# -------------------------------------------------------------
def build_master_checklist(wb, validations, subject_row_maps):
    dv_status, dv_priority, dv_conf, dv_rev, _, _, _ = validations

    ws = wb.create_sheet(title="📋 Master Checklist")
    ws.views.sheetView[0].showGridLines = True

    # Title Banner
    ws.merge_cells("A1:K1")
    title_cell = ws["A1"]
    title_cell.value = "  ALL SUBJECTS MASTER STUDY CHECKLIST — 672 TOPICS DYNAMIC REGISTRY"
    title_cell.fill = FILL_BANNER
    title_cell.font = FONT_BANNER
    ws.row_dimensions[1].height = 36

    ws.merge_cells("L1:M1")
    back_cell = ws["L1"]
    back_cell.value = "⮌ Back to Dashboard"
    back_cell.fill = PatternFill(start_color=NAVY_DARK, end_color=NAVY_DARK, fill_type="solid")
    back_cell.font = FONT_BACK_LINK
    back_cell.alignment = ALIGN_CENTER
    back_cell.hyperlink = "#'📊 Dashboard'!A1"

    ws.merge_cells("A2:M2")
    sub_cell = ws["A2"]
    sub_cell.value = "  Unified central registry dynamically synced with all 7 subject sheets. Changes made in subject sheets reflect here automatically."
    sub_cell.fill = PatternFill(start_color=NAVY_LIGHT, end_color=NAVY_LIGHT, fill_type="solid")
    sub_cell.font = FONT_SUBBANNER
    ws.row_dimensions[2].height = 22

    # Headers on Row 4
    headers = [
        ("ID", 10),
        ("Subject", 24),
        ("Code", 10),
        ("Unit #", 9),
        ("Unit / Module Name", 32),
        ("Granular Subtopic / Concept", 56),
        ("Type", 16),
        ("Status", 14),
        ("Priority", 12),
        ("Confidence", 15),
        ("Revs", 8),
        ("Date Done", 12),
        ("Key Book Reference / Formula Notes", 36)
    ]

    for col_idx, (h_text, w) in enumerate(headers, start=1):
        cell = ws.cell(row=4, column=col_idx, value=h_text)
        cell.fill = FILL_TH
        cell.font = FONT_TH
        cell.alignment = ALIGN_CENTER if col_idx not in [2, 5, 6, 13] else ALIGN_LEFT
        cell.border = BORDER_HEADER
    ws.row_dimensions[4].height = 28

    ws.add_data_validation(dv_status)
    ws.add_data_validation(dv_priority)
    ws.add_data_validation(dv_conf)
    ws.add_data_validation(dv_rev)

    # Populate all topics
    current_row = 5
    topic_counter = 1

    for s in SUBJECTS_DATA:
        s_id = s["id"]
        sheet = s["sheet_name"]
        prefix = s["prefix"]
        s_row_map = subject_row_maps[s_id] # list of (topic_num, row_in_subject_sheet)

        t_idx_in_subj = 0

        for u in s["units"]:
            u_id = u["unit_id"]
            u_name = u["unit_name"]
            for t_title, t_type, t_prio, t_notes in u["topics"]:
                r = current_row
                ws.row_dimensions[r].height = 22
                bg_fill = FILL_ZEBRA_EVEN if topic_counter % 2 == 0 else FILL_ZEBRA_ODD

                # Corresponding row in subject sheet
                _, subj_row = s_row_map[t_idx_in_subj]

                # ID
                t_id = f"{prefix}-{topic_counter:03d}"
                ws.cell(row=r, column=1, value=t_id).alignment = ALIGN_CENTER

                # Subject (with hyperlink to subject sheet)
                c_subj = ws.cell(row=r, column=2, value=s["name"])
                c_subj.alignment = ALIGN_LEFT
                c_subj.font = FONT_LINK
                c_subj.hyperlink = f"#'{sheet}'!A{subj_row}"

                # Code
                ws.cell(row=r, column=3, value=s["code"]).alignment = ALIGN_CENTER
                # Unit #
                ws.cell(row=r, column=4, value=u_id).alignment = ALIGN_CENTER
                # Unit Name
                ws.cell(row=r, column=5, value=u_name).alignment = ALIGN_LEFT
                # Granular Topic
                ws.cell(row=r, column=6, value=t_title).alignment = ALIGN_LEFT
                # Type
                ws.cell(row=r, column=7, value=t_type).alignment = ALIGN_CENTER

                # Dynamically linked Status from subject sheet:
                c_status = ws.cell(row=r, column=8, value=f"='{sheet}'!E{subj_row}")
                c_status.alignment = ALIGN_CENTER
                dv_status.add(c_status)

                # Dynamically linked Priority from subject sheet:
                c_prio = ws.cell(row=r, column=9, value=f"='{sheet}'!F{subj_row}")
                c_prio.alignment = ALIGN_CENTER
                dv_priority.add(c_prio)

                # Dynamically linked Confidence:
                c_conf = ws.cell(row=r, column=10, value=f"='{sheet}'!G{subj_row}")
                c_conf.alignment = ALIGN_CENTER
                dv_conf.add(c_conf)

                # Dynamically linked Revisions:
                c_rev = ws.cell(row=r, column=11, value=f"='{sheet}'!H{subj_row}")
                c_rev.alignment = ALIGN_CENTER
                dv_rev.add(c_rev)

                # Dynamically linked Date Done:
                ws.cell(row=r, column=12, value=f"='{sheet}'!I{subj_row}").alignment = ALIGN_CENTER

                # Dynamically linked Notes:
                ws.cell(row=r, column=13, value=f"='{sheet}'!J{subj_row}").alignment = ALIGN_LEFT

                for c in range(1, 14):
                    cell = ws.cell(row=r, column=c)
                    if c != 2:
                        cell.font = FONT_REGULAR
                    cell.border = BORDER_CELL
                    cell.fill = bg_fill

                t_idx_in_subj += 1
                topic_counter += 1
                current_row += 1

    last_row = current_row - 1

    # Auto Filter
    ws.auto_filter.ref = f"A4:M{last_row}"

    # Freeze panes at row 5
    ws.freeze_panes = "A5"

    # Set column widths
    for col_idx, (_, w) in enumerate(headers, start=1):
        col_letter = get_column_letter(col_idx)
        ws.column_dimensions[col_letter].width = w

    # Apply conditional formatting
    apply_conditional_formatting(ws, "H", "I", 5, last_row)


# -------------------------------------------------------------
# 4. BUILD LABS & PRACTICALS TAB
# -------------------------------------------------------------
def build_labs_tab(wb, validations):
    _, _, _, _, dv_lab_status, dv_lab_viva, dv_lab_signed = validations

    ws = wb.create_sheet(title="🧪 Labs & Practicals")
    ws.views.sheetView[0].showGridLines = True

    # Title Banner
    ws.merge_cells("A1:H1")
    title_cell = ws["A1"]
    title_cell.value = "  LABORATORY EXPERIMENTS & PRACTICALS MASTER CHECKLIST"
    title_cell.fill = FILL_BANNER
    title_cell.font = FONT_BANNER
    ws.row_dimensions[1].height = 36

    ws.merge_cells("I1:J1")
    back_cell = ws["I1"]
    back_cell.value = "⮌ Back to Dashboard"
    back_cell.fill = PatternFill(start_color=NAVY_DARK, end_color=NAVY_DARK, fill_type="solid")
    back_cell.font = FONT_BACK_LINK
    back_cell.alignment = ALIGN_CENTER
    back_cell.hyperlink = "#'📊 Dashboard'!A1"

    ws.merge_cells("A2:J2")
    sub_cell = ws["A2"]
    sub_cell.value = "  DCHD Lab (2 cr), SnS Lab (1 cr), ACD Lab (1 cr), MNI Lab + Mini-Project (1 cr), FoML Lab (25%). Labs are the foundation floor."
    sub_cell.fill = PatternFill(start_color=NAVY_LIGHT, end_color=NAVY_LIGHT, fill_type="solid")
    sub_cell.font = FONT_SUBBANNER
    ws.row_dimensions[2].height = 22

    # Headers on row 4
    headers = [
        ("Course / Lab", 18),
        ("Code", 12),
        ("Exp #", 10),
        ("Experiment Title & Key Practical Objective", 58),
        ("Platform / Tools", 30),
        ("Deliverable", 22),
        ("Journal / Code", 16),
        ("Viva Prep", 14),
        ("Faculty Sign", 14),
        ("Submission & Viva Notes", 32)
    ]

    for col_idx, (h_text, _) in enumerate(headers, start=1):
        cell = ws.cell(row=4, column=col_idx, value=h_text)
        cell.fill = FILL_TH
        cell.font = FONT_TH
        cell.alignment = ALIGN_CENTER if col_idx not in [1, 4, 10] else ALIGN_LEFT
        cell.border = BORDER_HEADER
    ws.row_dimensions[4].height = 28

    ws.add_data_validation(dv_lab_status)
    ws.add_data_validation(dv_lab_viva)
    ws.add_data_validation(dv_lab_signed)

    current_row = 5
    counter = 1

    for lab in LABS_DATA:
        subj = lab["subject"]
        code = lab["code"]
        target = lab["target"]

        # Subject Lab Banner
        ws.merge_cells(f"A{current_row}:J{current_row}")
        hdr_cell = ws[f"A{current_row}"]
        hdr_cell.value = f"  🔬 {subj.upper()} [{code}] — {lab['credits']} • Strategy: {target}"
        hdr_cell.fill = FILL_UNIT_HDR
        hdr_cell.font = FONT_UNIT_HDR
        hdr_cell.alignment = ALIGN_LEFT
        ws.row_dimensions[current_row].height = 26
        for c in range(1, 11):
            ws.cell(row=current_row, column=c).border = UNIT_BORDER

        current_row += 1

        for exp_id, exp_title, exp_tools, exp_deliv in lab["experiments"]:
            r = current_row
            ws.row_dimensions[r].height = 22
            bg_fill = FILL_ZEBRA_EVEN if counter % 2 == 0 else FILL_ZEBRA_ODD

            ws.cell(row=r, column=1, value=subj).alignment = ALIGN_LEFT
            ws.cell(row=r, column=2, value=code).alignment = ALIGN_CENTER
            ws.cell(row=r, column=3, value=exp_id).alignment = ALIGN_CENTER
            ws.cell(row=r, column=4, value=exp_title).alignment = ALIGN_LEFT
            ws.cell(row=r, column=5, value=exp_tools).alignment = ALIGN_LEFT
            ws.cell(row=r, column=6, value=exp_deliv).alignment = ALIGN_CENTER

            # Journal Status
            c_stat = ws.cell(row=r, column=7, value="Not Started")
            c_stat.alignment = ALIGN_CENTER
            dv_lab_status.add(c_stat)

            # Viva Prep
            c_viva = ws.cell(row=r, column=8, value="Unprepared")
            c_viva.alignment = ALIGN_CENTER
            dv_lab_viva.add(c_viva)

            # Faculty Sign
            c_sign = ws.cell(row=r, column=9, value="Pending")
            c_sign.alignment = ALIGN_CENTER
            dv_lab_signed.add(c_sign)

            ws.cell(row=r, column=10, value="").alignment = ALIGN_LEFT

            for c in range(1, 11):
                cell = ws.cell(row=r, column=c)
                cell.font = FONT_REGULAR
                cell.border = BORDER_CELL
                cell.fill = bg_fill

            counter += 1
            current_row += 1

    last_row = current_row - 1

    # Freeze panes
    ws.freeze_panes = "A5"

    # Set column widths
    for col_idx, (_, w) in enumerate(headers, start=1):
        col_letter = get_column_letter(col_idx)
        ws.column_dimensions[col_letter].width = w

    # Lab conditional formatting
    ws.conditional_formatting.add(
        f"G5:G{last_row}",
        CellIsRule(operator="equal", formula=['"Completed"'], fill=FILL_MASTERED, font=FONT_MASTERED)
    )
    ws.conditional_formatting.add(
        f"G5:G{last_row}",
        CellIsRule(operator="equal", formula=['"In Progress"'], fill=FILL_PROGRESS, font=FONT_PROGRESS)
    )
    ws.conditional_formatting.add(
        f"H5:H{last_row}",
        CellIsRule(operator="equal", formula=['"Ready"'], fill=FILL_MASTERED, font=FONT_MASTERED)
    )
    ws.conditional_formatting.add(
        f"I5:I{last_row}",
        CellIsRule(operator="equal", formula=['"Approved"'], fill=FILL_MASTERED, font=FONT_MASTERED)
    )


# -------------------------------------------------------------
# MAIN EXECUTION
# -------------------------------------------------------------
def main():
    print("Generating VNIT ECE Sem 3 Master Topicwise Study Checklist...")
    wb = openpyxl.Workbook()

    validations = create_validations()

    # 1. Dashboard Tab
    print("  -> Creating 📊 Dashboard...")
    build_dashboard(wb)

    # 2. Individual Subject Tabs (Generate these first so row mappings are exact)
    subject_row_maps = {}
    for s in SUBJECTS_DATA:
        print(f"  -> Creating subject tab: {s['sheet_name']}...")
        row_map = build_subject_tab(wb, s, validations)
        subject_row_maps[s["id"]] = row_map

    # 3. Master Checklist Tab (Uses subject_row_maps for dynamic links)
    print("  -> Creating 📋 Master Checklist (dynamically linked to subjects)...")
    build_master_checklist(wb, validations, subject_row_maps)

    # 4. Labs & Practicals Tab
    print("  -> Creating 🧪 Labs & Practicals...")
    build_labs_tab(wb, validations)

    # Reorder sheets into optimal browsing sequence: Dashboard, Master Checklist, Subjects 1-7, Labs
    ordered_sheet_names = [
        "📊 Dashboard",
        "📋 Master Checklist",
        "1. Linear Algebra",
        "2. DCHD",
        "3. Signals & Systems",
        "4. EMFT",
        "5. ACD",
        "6. MNI",
        "7. FoML",
        "🧪 Labs & Practicals"
    ]
    wb._sheets = [wb[name] for name in ordered_sheet_names]

    # Save workbook
    wb.save(OUTPUT_PATH)
    print(f"Successfully generated: {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
