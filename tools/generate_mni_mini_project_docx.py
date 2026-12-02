#!/usr/bin/env python3
"""
Generate an MNI Journal Style DOCX report for:
ECL204 Measurements & Instrumentation Mini-Project:
Embedded Real-Time Audio Signal Conditioning & Measurement System (ESP32-S3 Guitar Pedal).
Strictly follows VNIT MNI Journal structure: Aim, Apparatus, Circuit Diagram & Pin Mapping, Theory (ADC/DAC), Result, Conclusion.
"""

from pathlib import Path
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=60, bottom=60, left=90, right=90):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._element.get_or_add_tcPr().append(shading_elm)

def set_table_borders(table, color="B0C4DE"):
    tblPr = table._element.xpath('w:tblPr')
    if tblPr:
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
            f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="{color}"/>'
            f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'<w:insideV w:val="none"/>'
            f'<w:left w:val="none"/>'
            f'<w:right w:val="none"/>'
            f'</w:tblBorders>'
        )
        tblPr[0].append(borders)

def build_document():
    doc = docx.Document()

    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(3)

    NAVY = RGBColor(0x1B, 0x36, 0x5D)
    STEEL = RGBColor(0x2B, 0x54, 0x7E)
    DARK_TEXT = RGBColor(0x22, 0x22, 0x22)

    # 1. Header Banner
    p_header = doc.add_paragraph()
    p_header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_header.paragraph_format.space_after = Pt(2)
    
    r_inst = p_header.add_run("VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR\n")
    r_inst.font.name = 'Calibri'
    r_inst.font.size = Pt(12)
    r_inst.font.bold = True
    r_inst.font.color.rgb = NAVY

    r_dept = p_header.add_run("DEPARTMENT OF ELECTRONICS & COMMUNICATION ENGINEERING\n")
    r_dept.font.name = 'Calibri'
    r_dept.font.size = Pt(10)
    r_dept.font.bold = True
    r_dept.font.color.rgb = STEEL

    r_sub = p_header.add_run("ECL204: MEASUREMENT AND INSTRUMENTATION LABORATORY\n")
    r_sub.font.name = 'Calibri'
    r_sub.font.size = Pt(9.5)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    # Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(6)
    r_title = p_title.add_run("LABORATORY MINI-PROJECT REPORT\nDesign and Study of an ESP32-S3 Guitar Pedal")
    r_title.font.name = 'Calibri'
    r_title.font.size = Pt(13)
    r_title.font.bold = True
    r_title.font.color.rgb = NAVY

    # Metadata Box
    meta_table = doc.add_table(rows=3, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_table.autofit = False
    col_widths = [Inches(3.3), Inches(3.4)]

    meta_data = [
        [("Candidate Names / Roll Nos:", True), ("Thrishanth Arunan (Roll 34) & Siddharth Sharma (Roll 68)", False)],
        [("Branch / Section / Batch:", True), ("B.Tech ECE, 3rd Semester, Section A, Batch 2", False)],
        [("Course Faculty / In-Charge:", True), ("Dr. Surender Sir (Coordinator) & Er. Pratik Khapre Sir (Lab In-Charge)", False)]
    ]
    for row_idx, row_content in enumerate(meta_data):
        for col_idx, (text, is_bold) in enumerate(row_content):
            cell = meta_table.cell(row_idx, col_idx)
            cell.width = col_widths[col_idx]
            set_cell_margins(cell, top=35, bottom=35, left=70, right=70)
            set_cell_shading(cell, "F2F5F8" if row_idx % 2 == 0 else "FFFFFF")
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.size = Pt(9)
            r.font.bold = is_bold
            r.font.color.rgb = NAVY if is_bold else DARK_TEXT
    set_table_borders(meta_table, "B0C4DE")
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_heading(num_str, title_str):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(9)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(f"{num_str}. {title_str}")
        r.font.name = 'Calibri'
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = NAVY
        return p

    def add_subheading(num_str, title_str):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"{num_str} {title_str}")
        r.font.name = 'Calibri'
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = STEEL
        return p

    # --- 1. AIM ---
    add_heading("1", "Aim")
    p = doc.add_paragraph()
    p.add_run(
        "To achieve audio passthrough and Digital signal processing using multi-bit delta sigma ADC and DAC and ESP-32."
    )

    # --- 2. APPARATUS ---
    add_heading("2", "Apparatus & Components")
    app_table = doc.add_table(rows=8, cols=3)
    app_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    widths = [Inches(0.8), Inches(2.7), Inches(3.2)]
    headers = ["S.No.", "Component / Module", "Specification"]
    for c_idx, h in enumerate(headers):
        cell = app_table.cell(0, c_idx)
        cell.width = widths[c_idx]
        set_cell_margins(cell, 45, 45, 55, 55)
        set_cell_shading(cell, "1B365D")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    app_data = [
        ["1", "Microcontroller Board", "ESP32-S3-WROOM-1 (240 MHz, 8MB PSRAM)"],
        ["2", "Audio ADC Module", "TI PCM1808 (24-bit ΔΣ, 96 kHz)"],
        ["3", "Audio DAC Module", "TI PCM5102A (32-bit ΔΣ, 384 kHz)"],
        ["4", "Operational Amplifier IC", "TI TL072 (Dual JFET Input)"],
        ["5", "Voltage Regulator", "AMS1117-3.3 LDO (3.3V DC Rail)"],
        ["6", "Passives & Transducer", "1MΩ, 100kΩ Resistors, 0.1µF, 10µF Capacitors, Guitar Pickup"],
        ["7", "Controls & Readout", "100k Linear Potentiometers, 1.3\" I2C OLED Display"]
    ]
    for r_idx, row in enumerate(app_data):
        for c_idx, val in enumerate(row):
            cell = app_table.cell(r_idx + 1, c_idx)
            cell.width = widths[c_idx]
            set_cell_margins(cell, 35, 35, 50, 50)
            set_cell_shading(cell, "F9FAFC" if r_idx % 2 == 0 else "FFFFFF")
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif c_idx == 1:
                r.font.bold = True
                r.font.color.rgb = NAVY
    set_table_borders(app_table, "B0C4DE")
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # --- 3. CIRCUIT DIAGRAMS & PIN MAPPING ---
    add_heading("3", "Circuit Diagrams & Pin Mapping")
    add_subheading("3.1", "Schematic & Architecture Diagram")

    # Embed Circuit Diagram Image
    img_path = Path("/Users/sidd/Desktop/padhai/sem3/06-mni-lab/mini-project/circuit_diagram.png")
    if img_path.exists():
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(4)
        p_img.paragraph_format.space_after = Pt(3)
        run_img = p_img.add_run()
        run_img.add_picture(str(img_path), width=Inches(6.2))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(6)
        r_cap = p_cap.add_run("Figure 1: (Top) Analog Front-End TL072 JFET Buffer Schematic with 1.65V Virtual Ground; (Bottom) System Interconnect & Synchronous I2S Bus Architecture.")
        r_cap.font.size = Pt(8)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x55, 0x55, 0x55)

    add_subheading("3.2", "Pin Mapping Table")
    
    pin_table = doc.add_table(rows=18, cols=3)
    pin_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    pin_widths = [Inches(2.5), Inches(2.2), Inches(2.0)]
    pin_headers = ["Function / Subsystem", "Signal Name", "GPIO / Connection"]
    for c_idx, h in enumerate(pin_headers):
        cell = pin_table.cell(0, c_idx)
        cell.width = pin_widths[c_idx]
        set_cell_margins(cell, 45, 45, 55, 55)
        set_cell_shading(cell, "1B365D")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    pin_data = [
        ["I2S Shared Clock", "BCLK (Bit Clock)", "GPIO 5"],
        ["I2S Shared Clock", "WS / LRCLK (Word Select)", "GPIO 6"],
        ["I2S to DAC (PCM5102)", "DOUT (Data Out)", "GPIO 15"],
        ["I2S from ADC (PCM1808)", "DIN (Data In)", "GPIO 7"],
        ["I2S Master Clock", "SCK / MCLK (PCM1808)", "GPIO 2"],
        ["OLED Display (I2C)", "SDA", "GPIO 8"],
        ["OLED Display (I2C)", "SCL", "GPIO 18"],
        ["Footswitch 1 (3PDT)", "Digital In (Loop/Effect Select)", "GPIO 11"],
        ["Footswitch 2", "Digital In (Tap-Tempo)", "GPIO 12"],
        ["Momentary Switch", "Digital In (Loop Trigger)", "GPIO 13"],
        ["Potentiometer 1", "ADC1_CH (Mix / Level)", "GPIO 3"],
        ["Potentiometer 3", "ADC1_CH (Feedback / Depth)", "GPIO 1"],
        ["Common Ground", "Ground (System Common)", "GND Pin"],
        ["PCM1808 Mode Select", "MD0, MD1, FMT (Slave Mode, I2S)", "GND Pin"],
        ["PCM5102 Mode Select", "FMT, FLT, DEMP (I2S Format)", "GND Pin"],
        ["PCM5102 System Clock", "SCK (Grounded enables internal PLL)", "GND Pin"],
        ["PCM5102 Soft Mute", "XSMT (High = Soft Unmute)", "3V3 Pin"]
    ]
    for r_idx, row in enumerate(pin_data):
        for c_idx, val in enumerate(row):
            cell = pin_table.cell(r_idx + 1, c_idx)
            cell.width = pin_widths[c_idx]
            set_cell_margins(cell, 30, 30, 45, 45)
            set_cell_shading(cell, "F9FAFC" if r_idx % 2 == 0 else "FFFFFF")
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(8)
            if c_idx == 0:
                r.font.bold = True
                r.font.color.rgb = NAVY
            elif c_idx == 2:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r.font.bold = True
                r.font.color.rgb = RGBColor(0x8B, 0x00, 0x00) if "GPIO" in val else STEEL
    set_table_borders(pin_table, "B0C4DE")
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # --- 4. THEORY ---
    add_heading("4", "Theory & Working Principles")
    
    add_subheading("4.1", "Delta-Sigma (ΔΣ) Conversion Principles")
    p = doc.add_paragraph()
    p.add_run(
        "Delta-Sigma (ΔΣ) conversion achieves high-resolution audio digitization through three fundamental processes:\n"
        "1. Oversampling: The input signal is sampled at a frequency significantly higher than the Nyquist rate (64·fs = 2.8224 MHz). "
        "Oversampling spreads the constant quantization noise power across a much wider frequency spectrum, drastically reducing the noise level within the audible audio band (20 Hz – 20 kHz).\n"
        "2. Noise Shaping: The feedback modulator acts as a high-pass filter for quantization noise while passing the audio signal unchanged. "
        "This pushes most quantization noise into high, inaudible frequencies well above 20 kHz.\n"
        "3. Decimation & Interpolation: In the ADC, a digital decimation low-pass filter eliminates out-of-band shaped noise and downsamples "
        "the signal to high-resolution (24-bit) PCM words at 44.1 kHz. In the DAC, multi-bit digital interpolation reconstructs a smooth, low-distortion analog waveform."
    )

    add_subheading("4.2", "Texas Instruments PCM1808 Audio ADC")
    p = doc.add_paragraph()
    p.add_run(
        "The PCM1808 is a 24-bit stereo Delta-Sigma analog-to-digital converter operating in slave mode:\n"
        "• Modulator & Performance: Features a 64x oversampling delta-sigma modulator delivering 99 dB Signal-to-Noise Ratio (SNR) and 99 dB dynamic range.\n"
        "• Master Clock Requirement: Requires an external system clock of fMCLK = 256·fs = 11.2896 MHz, generated precisely by the ESP32-S3 on GPIO 2.\n"
        "• Single-Ended Input: Its analog input operates with an internal 1.65V DC reference (Vcc/2), seamlessly coupling with the AFE virtual ground.\n"
        "• Hardware Mode Selection: Grounding mode pins MD0, MD1, and FMT hardwires the device to 24-bit standard I2S slave mode."
    )

    add_subheading("4.3", "Texas Instruments PCM5102A Audio DAC")
    p = doc.add_paragraph()
    p.add_run(
        "The PCM5102A is an advanced 32-bit stereo Delta-Sigma digital-to-analog converter with integrated hardware acceleration:\n"
        "• Integrated Phase-Locked Loop (PLL): Tying the SCK input pin to ground instructs the internal PLL to automatically derive its master clock "
        "directly from the incoming I2S Bit Clock (BCLK). This eliminates the need for a dedicated external MCLK line to the DAC.\n"
        "• DirectPath™ Architecture: An internal charge pump generates an autonomous negative supply rail. This allows the DAC to output a true "
        "ground-centered 2.1 Vrms bipolar audio waveform without DC offset. Consequently, bulky DC-blocking capacitors are eliminated, preserving low-end bass response and avoiding turn-on pop noise.\n"
        "• Configuration Strapping: FMT, FLT, and DEMP are grounded for standard I2S data, low-latency digital filtering, and de-emphasis disabled. XSMT is pulled to +3.3V to release soft mute."
    )

    add_subheading("4.4", "Inter-IC Sound (I2S) Serial Communication Bus")
    p = doc.add_paragraph()
    p.add_run(
        "Communication between the ESP32-S3, ADC, and DAC takes place synchronously over the 3-wire/4-wire I2S bus at 44.1 kHz:\n"
        "• Bit Clock (BCLK, GPIO 5): Runs at fBCLK = 2 · 32 · fs = 2.8224 MHz, clocking each individual data bit.\n"
        "• Word Select (WS / LRCLK, GPIO 6): Runs at 44.1 kHz, designating Left channel when LOW and Right channel when HIGH.\n"
        "• Data Lines (DIN on GPIO 7, DOUT on GPIO 15): Synchronous serial data streams transferred directly into and out of ESP32-S3 internal memory using Direct Memory Access (DMA), guaranteeing real-time, jitter-free audio throughput."
    )

    # --- 5. RESULTS ---
    add_heading("5", "Results")
    p1 = doc.add_paragraph()
    p1.paragraph_format.left_indent = Inches(0.25)
    r1 = p1.add_run("1. Audio passthrough was achieved.")
    r1.font.bold = True
    
    p2 = doc.add_paragraph()
    p2.paragraph_format.left_indent = Inches(0.25)
    r2 = p2.add_run("2. Intended digital signal processing (delay and loop effect) was successfully implemented.")
    r2.font.bold = True

    # --- 6. CONCLUSION ---
    add_heading("6", "Conclusion")
    p = doc.add_paragraph()
    p.add_run(
        "A real-time embedded audio signal processing system was successfully designed and tested using the ESP32-S3 microcontroller "
        "interfaced with the PCM1808 Delta-Sigma ADC and PCM5102A DAC over the I2S bus. High-fidelity audio passthrough and digital delay/looper "
        "effects were achieved with low latency and clean conversion. The project demonstrates the practical application of oversampling converters, "
        "hardware clock synchronization, and digital audio communication in embedded instrumentation."
    )

    out_path_1 = Path("/Users/sidd/Desktop/padhai/sem3/06-mni-lab/mini-project/MNI_Mini_Project_Report_ESP32_Guitar_Pedal.docx")
    out_path_2 = Path("/Users/sidd/Desktop/padhai/docs/esp-guitar-pedal/MNI_Mini_Project_Report_ESP32_Guitar_Pedal.docx")
    
    doc.save(str(out_path_1))
    doc.save(str(out_path_2))
    print(f"Generated MNI Journal Style DOCX successfully at:\n  {out_path_1}\n  {out_path_2}")

if __name__ == "__main__":
    build_document()
