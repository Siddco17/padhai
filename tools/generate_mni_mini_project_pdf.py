#!/usr/bin/env python3
"""
Generate an MNI Journal Style PDF report for:
ECL204 Measurements & Instrumentation Mini-Project:
Embedded Real-Time Audio Signal Conditioning & Measurement System (ESP32-S3 Guitar Pedal).
Strictly follows VNIT MNI Journal structure: Aim, Apparatus, Circuit Diagram & Pin Mapping, Theory (ADC/DAC), Result, Conclusion.
"""

from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, Image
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
            self.draw_page_number(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_number(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#666666"))
        
        # Header on later pages
        if self._pageNumber > 1:
            self.drawString(54, 800, "VNIT Nagpur — ECL204 MNI Laboratory Mini-Project Journal Report")
            self.setStrokeColor(colors.HexColor("#D0D7DE"))
            self.setLineWidth(0.5)
            self.line(54, 792, 541, 792)
            
        # Footer on all pages
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(541, 35, page_text)
        self.drawString(54, 35, "Thrishanth Arunan (34) & Siddharth Sharma (68) — Batch 2, Section A")
        self.setStrokeColor(colors.HexColor("#D0D7DE"))
        self.setLineWidth(0.5)
        self.line(54, 46, 541, 46)
        self.restoreState()

def build_pdf():
    out_path_1 = Path("/Users/sidd/Desktop/padhai/sem3/06-mni-lab/mini-project/MNI_Mini_Project_Report_ESP32_Guitar_Pedal.pdf")
    out_path_2 = Path("/Users/sidd/Desktop/padhai/docs/esp-guitar-pedal/MNI_Mini_Project_Report_ESP32_Guitar_Pedal.pdf")

    doc = SimpleDocTemplate(
        str(out_path_1),
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    PRIMARY = colors.HexColor("#1B365D")   # Deep Navy
    SECONDARY = colors.HexColor("#2B547E") # Steel Blue
    DARK_TEXT = colors.HexColor("#222222") # Charcoal
    LIGHT_BG = colors.HexColor("#F4F6F9")  # Table background alternate
    BORDER_COLOR = colors.HexColor("#B0C4DE")

    title_inst = ParagraphStyle(
        'InstTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=13,
        textColor=PRIMARY,
        alignment=1,
        spaceAfter=1
    )

    dept_title = ParagraphStyle(
        'DeptTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=11.5,
        textColor=SECONDARY,
        alignment=1,
        spaceAfter=1
    )

    sub_title = ParagraphStyle(
        'SubTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=10.5,
        textColor=colors.HexColor("#555555"),
        alignment=1,
        spaceAfter=6
    )

    proj_title = ParagraphStyle(
        'ProjTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=PRIMARY,
        alignment=1,
        spaceAfter=8
    )

    sec_heading = ParagraphStyle(
        'SecHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12.5,
        textColor=PRIMARY,
        spaceBefore=8,
        spaceAfter=3,
        keepWithNext=True
    )

    sub_heading = ParagraphStyle(
        'SubHeading',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8.5,
        leading=11,
        textColor=SECONDARY,
        spaceBefore=5,
        spaceAfter=2,
        keepWithNext=True
    )

    body = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=11,
        textColor=DARK_TEXT,
        spaceAfter=3
    )

    caption_style = ParagraphStyle(
        'ImgCaption',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor("#555555"),
        alignment=1,
        spaceBefore=3,
        spaceAfter=5
    )

    table_cell = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=DARK_TEXT
    )

    table_cell_center = ParagraphStyle(
        'TableCellCenter',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=9.5,
        textColor=DARK_TEXT,
        alignment=1
    )

    table_cell_bold = ParagraphStyle(
        'TableCellBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=9.5,
        textColor=PRIMARY
    )

    table_cell_code = ParagraphStyle(
        'TableCellCode',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor("#8B0000"),
        alignment=1
    )

    table_cell_header = ParagraphStyle(
        'TableCellHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.white,
        alignment=1
    )

    story = []

    # Title Banner
    story.append(Paragraph("VISVESVARAYA NATIONAL INSTITUTE OF TECHNOLOGY, NAGPUR", title_inst))
    story.append(Paragraph("DEPARTMENT OF ELECTRONICS & COMMUNICATION ENGINEERING", dept_title))
    story.append(Paragraph("ECL204: MEASUREMENT AND INSTRUMENTATION LABORATORY", sub_title))
    story.append(HRFlowable(width="100%", thickness=1, color=PRIMARY, spaceAfter=6))

    story.append(Paragraph("LABORATORY MINI-PROJECT REPORT<br/><font size='9.5' color='#2B547E'>Design and Study of an ESP32-S3 Guitar Pedal</font>", proj_title))

    # Candidate Info Table
    meta_data = [
        [
            Paragraph("<b>Candidate Names / Roll Nos:</b>", table_cell_bold),
            Paragraph("Thrishanth Arunan (Roll 34) &amp; Siddharth Sharma (Roll 68)", table_cell)
        ],
        [
            Paragraph("<b>Branch / Section / Batch:</b>", table_cell_bold),
            Paragraph("B.Tech ECE, 3rd Semester, Section A, Batch 2", table_cell)
        ],
        [
            Paragraph("<b>Course Faculty / In-Charge:</b>", table_cell_bold),
            Paragraph("Dr. Surender Sir (Coordinator) &amp; Er. Pratik Khapre Sir (Lab In-Charge)", table_cell)
        ]
    ]

    t_meta = Table(meta_data, colWidths=[120, 367])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT_BG),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 6))

    # 1. AIM
    story.append(Paragraph("1. Aim", sec_heading))
    story.append(Paragraph(
        "To achieve audio passthrough and Digital signal processing using multi-bit delta sigma ADC and DAC and ESP-32.", body
    ))

    # 2. APPARATUS
    story.append(Paragraph("2. Apparatus & Components", sec_heading))
    app_data = [
        [Paragraph("S.No.", table_cell_header), Paragraph("Component / Module", table_cell_header), Paragraph("Specification", table_cell_header)],
        [Paragraph("1", table_cell_center), Paragraph("Microcontroller Board", table_cell_bold), Paragraph("ESP32-S3-WROOM-1 (240 MHz, 8MB PSRAM)", table_cell)],
        [Paragraph("2", table_cell_center), Paragraph("Audio ADC Module", table_cell_bold), Paragraph("TI PCM1808 (24-bit ΔΣ, 96 kHz)", table_cell)],
        [Paragraph("3", table_cell_center), Paragraph("Audio DAC Module", table_cell_bold), Paragraph("TI PCM5102A (32-bit ΔΣ, 384 kHz)", table_cell)],
        [Paragraph("4", table_cell_center), Paragraph("Operational Amplifier IC", table_cell_bold), Paragraph("TI TL072 (Dual JFET Input)", table_cell)],
        [Paragraph("5", table_cell_center), Paragraph("Voltage Regulator", table_cell_bold), Paragraph("AMS1117-3.3 LDO (3.3V DC Rail)", table_cell)],
        [Paragraph("6", table_cell_center), Paragraph("Passives &amp; Transducer", table_cell_bold), Paragraph("1MΩ, 100kΩ Resistors, 0.1µF, 10µF Capacitors, Guitar Pickup", table_cell)],
        [Paragraph("7", table_cell_center), Paragraph("Controls &amp; Readout", table_cell_bold), Paragraph("100k Linear Potentiometers, 1.3\" I2C OLED Display", table_cell)]
    ]
    t_app = Table(app_data, colWidths=[40, 187, 260])
    t_app.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [LIGHT_BG, colors.white]),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('ALIGN', (0,0), (0,-1), 'CENTER'),
    ]))
    story.append(t_app)
    story.append(Spacer(1, 6))

    # 3. CIRCUIT DIAGRAMS & PIN MAPPING
    story.append(Paragraph("3. Circuit Diagrams & Pin Mapping", sec_heading))
    story.append(Paragraph("3.1 Schematic & Architecture Diagram", sub_heading))

    img_path = Path("/Users/sidd/Desktop/padhai/sem3/06-mni-lab/mini-project/circuit_diagram.png")
    if img_path.exists():
        story.append(Image(str(img_path), width=470, height=376))
        story.append(Paragraph(
            "Figure 1: (Top) Analog Front-End TL072 JFET Buffer Schematic with 1.65V Virtual Ground; "
            "(Bottom) System Interconnect & Synchronous I2S Bus Architecture.", caption_style
        ))

    story.append(Paragraph("3.2 Pin Mapping Table", sub_heading))
    
    pin_data = [
        [Paragraph("Function / Subsystem", table_cell_header), Paragraph("Signal Name", table_cell_header), Paragraph("GPIO / Connection", table_cell_header)],
        [Paragraph("I2S Shared Clock", table_cell_bold), Paragraph("BCLK (Bit Clock)", table_cell), Paragraph("GPIO 5", table_cell_code)],
        [Paragraph("I2S Shared Clock", table_cell_bold), Paragraph("WS / LRCLK (Word Select)", table_cell), Paragraph("GPIO 6", table_cell_code)],
        [Paragraph("I2S to DAC (PCM5102)", table_cell_bold), Paragraph("DOUT (Data Out)", table_cell), Paragraph("GPIO 15", table_cell_code)],
        [Paragraph("I2S from ADC (PCM1808)", table_cell_bold), Paragraph("DIN (Data In)", table_cell), Paragraph("GPIO 7", table_cell_code)],
        [Paragraph("I2S Master Clock", table_cell_bold), Paragraph("SCK / MCLK (PCM1808)", table_cell), Paragraph("GPIO 2", table_cell_code)],
        [Paragraph("OLED Display (I2C)", table_cell_bold), Paragraph("SDA", table_cell), Paragraph("GPIO 8", table_cell_code)],
        [Paragraph("OLED Display (I2C)", table_cell_bold), Paragraph("SCL", table_cell), Paragraph("GPIO 18", table_cell_code)],
        [Paragraph("Footswitch 1 (3PDT)", table_cell_bold), Paragraph("Digital In (Loop/Effect Select)", table_cell), Paragraph("GPIO 11", table_cell_code)],
        [Paragraph("Footswitch 2", table_cell_bold), Paragraph("Digital In (Tap-Tempo)", table_cell), Paragraph("GPIO 12", table_cell_code)],
        [Paragraph("Momentary Switch", table_cell_bold), Paragraph("Digital In (Loop Trigger)", table_cell), Paragraph("GPIO 13", table_cell_code)],
        [Paragraph("Potentiometer 1", table_cell_bold), Paragraph("ADC1_CH (Mix / Level)", table_cell), Paragraph("GPIO 3", table_cell_code)],
        [Paragraph("Potentiometer 3", table_cell_bold), Paragraph("ADC1_CH (Feedback / Depth)", table_cell), Paragraph("GPIO 1", table_cell_code)],
        [Paragraph("Common Ground", table_cell_bold), Paragraph("Ground (System Common)", table_cell), Paragraph("GND Pin", table_cell_center)],
        [Paragraph("PCM1808 Mode Select", table_cell_bold), Paragraph("MD0, MD1, FMT (Slave Mode, I2S)", table_cell), Paragraph("GND Pin", table_cell_center)],
        [Paragraph("PCM5102 Mode Select", table_cell_bold), Paragraph("FMT, FLT, DEMP (I2S Format)", table_cell), Paragraph("GND Pin", table_cell_center)],
        [Paragraph("PCM5102 System Clock", table_cell_bold), Paragraph("SCK (Grounded enables internal PLL)", table_cell), Paragraph("GND Pin", table_cell_center)],
        [Paragraph("PCM5102 Soft Mute", table_cell_bold), Paragraph("XSMT (High = Soft Unmute)", table_cell), Paragraph("3V3 Pin", table_cell_center)]
    ]
    t_pin = Table(pin_data, colWidths=[167, 180, 140])
    t_pin.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), PRIMARY),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [LIGHT_BG, colors.white]),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_pin)
    story.append(Spacer(1, 6))

    # 4. THEORY
    story.append(Paragraph("4. Theory & Working Principles", sec_heading))
    story.append(Paragraph("4.1 Delta-Sigma (ΔΣ) Conversion Principles", sub_heading))
    story.append(Paragraph(
        "Delta-Sigma (ΔΣ) conversion achieves high-resolution audio digitization through three fundamental processes:<br/>"
        "<b>1. Oversampling:</b> The input signal is sampled at a frequency significantly higher than the Nyquist rate (64·fs = 2.8224 MHz). "
        "Oversampling spreads the constant quantization noise power across a much wider frequency spectrum, drastically reducing the noise level within the audible audio band (20 Hz – 20 kHz).<br/>"
        "<b>2. Noise Shaping:</b> The feedback modulator acts as a high-pass filter for quantization noise while passing the audio signal unchanged. "
        "This pushes most quantization noise into high, inaudible frequencies well above 20 kHz.<br/>"
        "<b>3. Decimation &amp; Interpolation:</b> In the ADC, a digital decimation low-pass filter eliminates out-of-band shaped noise and downsamples "
        "the signal to high-resolution (24-bit) PCM words at 44.1 kHz. In the DAC, multi-bit digital interpolation reconstructs a smooth, low-distortion analog waveform.", body
    ))

    story.append(Paragraph("4.2 Texas Instruments PCM1808 Audio ADC", sub_heading))
    story.append(Paragraph(
        "The PCM1808 is a 24-bit stereo Delta-Sigma analog-to-digital converter operating in slave mode:<br/>"
        "• <b>Modulator &amp; Performance:</b> Features a 64x oversampling delta-sigma modulator delivering 99 dB Signal-to-Noise Ratio (SNR) and 99 dB dynamic range.<br/>"
        "• <b>Master Clock Requirement:</b> Requires an external system clock of fMCLK = 256·fs = 11.2896 MHz, generated precisely by the ESP32-S3 on GPIO 2.<br/>"
        "• <b>Single-Ended Input:</b> Its analog input operates with an internal 1.65V DC reference (Vcc/2), seamlessly coupling with the AFE virtual ground.<br/>"
        "• <b>Hardware Mode Selection:</b> Grounding mode pins MD0, MD1, and FMT hardwires the device to 24-bit standard I2S slave mode.", body
    ))

    story.append(Paragraph("4.3 Texas Instruments PCM5102A Audio DAC", sub_heading))
    story.append(Paragraph(
        "The PCM5102A is an advanced 32-bit stereo Delta-Sigma digital-to-analog converter with integrated hardware acceleration:<br/>"
        "• <b>Integrated Phase-Locked Loop (PLL):</b> Tying the SCK input pin to ground instructs the internal PLL to automatically derive its master clock "
        "directly from the incoming I2S Bit Clock (BCLK). This eliminates the need for a dedicated external MCLK line to the DAC.<br/>"
        "• <b>DirectPath™ Architecture:</b> An internal charge pump generates an autonomous negative supply rail. This allows the DAC to output a true "
        "ground-centered 2.1 Vrms bipolar audio waveform without DC offset. Consequently, bulky DC-blocking capacitors are eliminated, preserving low-end bass response and avoiding turn-on pop noise.<br/>"
        "• <b>Configuration Strapping:</b> FMT, FLT, and DEMP are grounded for standard I2S data, low-latency digital filtering, and de-emphasis disabled. XSMT is pulled to +3.3V to release soft mute.", body
    ))

    story.append(Paragraph("4.4 Inter-IC Sound (I2S) Serial Communication Bus", sub_heading))
    story.append(Paragraph(
        "Communication between the ESP32-S3, ADC, and DAC takes place synchronously over the 3-wire/4-wire I2S bus at 44.1 kHz:<br/>"
        "• <b>Bit Clock (BCLK, GPIO 5):</b> Runs at fBCLK = 2 · 32 · fs = 2.8224 MHz, clocking each individual data bit.<br/>"
        "• <b>Word Select (WS / LRCLK, GPIO 6):</b> Runs at 44.1 kHz, designating Left channel when LOW and Right channel when HIGH.<br/>"
        "• <b>Data Lines (DIN on GPIO 7, DOUT on GPIO 15):</b> Synchronous serial data streams transferred directly into and out of ESP32-S3 internal memory using Direct Memory Access (DMA), guaranteeing real-time, jitter-free audio throughput.", body
    ))

    # 5. RESULTS
    story.append(Paragraph("5. Results", sec_heading))
    story.append(Paragraph("<b>1. Audio passthrough was achieved.</b>", body))
    story.append(Paragraph("<b>2. Intended digital signal processing (delay and loop effect) was successfully implemented.</b>", body))
    story.append(Spacer(1, 4))

    # 6. CONCLUSION
    story.append(Paragraph("6. Conclusion", sec_heading))
    story.append(Paragraph(
        "A real-time embedded audio signal processing system was successfully designed and tested using the ESP32-S3 microcontroller "
        "interfaced with the PCM1808 Delta-Sigma ADC and PCM5102A DAC over the I2S bus. High-fidelity audio passthrough and digital delay/looper "
        "effects were achieved with low latency and clean conversion. The project demonstrates the practical application of oversampling converters, "
        "hardware clock synchronization, and digital audio communication in embedded instrumentation.", body
    ))

    doc.build(story, canvasmaker=NumberedCanvas)
    
    import shutil
    shutil.copyfile(str(out_path_1), str(out_path_2))
    print(f"Generated MNI Journal Style PDF successfully at:\n  {out_path_1}\n  {out_path_2}")

if __name__ == "__main__":
    build_pdf()
