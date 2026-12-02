#!/usr/bin/env python3
"""Sem 3 chapter curiosity PDF — short intros that sell each chapter before you study it."""

from pathlib import Path

from fpdf import FPDF

OUT = Path("/Users/sidd/Desktop/padhai/sem3/_meta/Sem3_Chapter_Curiosity_Guide.pdf")
FONT_DIR = Path("/System/Library/Fonts/Supplemental")

# Warm ink-on-paper palette (not purple / cream AI default)
INK = (28, 28, 30)
MUTED = (90, 90, 95)
RULE = (180, 175, 168)
ACCENT = (140, 62, 42)  # brick / oxide
SOFT = (245, 242, 236)
BAND = (36, 48, 58)


SUBJECTS = [
    {
        "code": "FoML",
        "full": "Fundamentals of Machine Learning",
        "credits": "4 cr (OC)",
        "exam": "Fri 20 Nov",
        "hook": (
            "This is the course that turns math into judgment: "
            "given data, what should the machine believe — and how wrong can it be?"
        ),
        "chapters": [
            {
                "title": "Math for ML — probability, Bayes, and error",
                "learn": (
                    "You'll learn how uncertainty is written mathematically, and how Bayes' rule "
                    "updates a belief when new evidence arrives. Confusion matrices, precision, "
                    "and recall stop being buzzwords and become the language of 'was this model useful?'"
                ),
                "why": "Every classifier later in the course is just Bayes or a cousin of Bayes in disguise.",
            },
            {
                "title": "How learning is set up — train, validation, test",
                "learn": (
                    "You'll see why we split data, what overfitting looks like in practice, "
                    "and how supervised vs unsupervised problems ask different questions of the same dataset."
                ),
                "why": "This chapter is the hygiene that keeps later models from lying to you.",
            },
            {
                "title": "Linear regression — fit a line that means something",
                "learn": (
                    "You'll learn least squares as geometry (projection onto a subspace), "
                    "not just 'minimize error.' Overfitting shows up as a curve that hugs noise."
                ),
                "why": "This is the bridge to Linear Algebra — and the first model you can actually derive by hand.",
            },
            {
                "title": "Decision trees — questions that carve the space",
                "learn": (
                    "You'll learn how entropy and information gain decide which yes/no question "
                    "splits the data best, and how a tree grows from greedy local choices."
                ),
                "why": "Trees are readable: you can point at a path and say why the model voted that way.",
            },
            {
                "title": "Neural nets, gradient descent, backpropagation",
                "learn": (
                    "You'll see how stacked linear maps + nonlinearities become a universal function approximator, "
                    "and how gradients flow backward to nudge every weight a tiny bit smarter."
                ),
                "why": "This is the engine behind modern ML — the rest of the field is variants of this loop.",
            },
            {
                "title": "Clustering, PCA, and features",
                "learn": (
                    "You'll learn k-means for unlabeled structure, PCA for compressing high-dimensional data "
                    "into directions that keep the variance that matters, and why feature choice often beats model choice."
                ),
                "why": "Real datasets are messy; this chapter is how you make them thinkable.",
            },
            {
                "title": "SVMs and the geometry of margins (endsem depth)",
                "learn": (
                    "You'll meet the idea of the widest street between two classes — maximum margin — "
                    "and why kernels let you draw that street in a space you never compute explicitly."
                ),
                "why": "It's Linear Algebra + optimization wearing a classification jacket.",
            },
        ],
    },
    {
        "code": "LA",
        "full": "Linear Algebra for ML",
        "credits": "3 cr",
        "exam": "Mon 23 Nov",
        "hook": (
            "Not abstract theory for its own sake — this is the operating system under signals, "
            "estimation, PCA, and almost every FoML algorithm."
        ),
        "chapters": [
            {
                "title": "Systems of equations, Gaussian elimination, inverses",
                "learn": (
                    "You'll learn to turn a worded problem into Ax = b, reduce it with elimination, "
                    "and know when a unique solution exists — and when the matrix is lying to you."
                ),
                "why": "Everything later (least squares, eigen, SVD) starts from 'what does this matrix do to vectors?'",
            },
            {
                "title": "Vector spaces, subspaces, and the four fundamental subspaces",
                "learn": (
                    "You'll see column space, null space, row space, and left null space as four rooms "
                    "that every matrix lives in — and how dimension theorems connect them."
                ),
                "why": "This is the vocabulary that makes 'rank', 'independence', and 'basis' feel inevitable.",
            },
            {
                "title": "Linear maps — reflection, rotation, projection",
                "learn": (
                    "You'll treat matrices as machines that stretch and rotate space. "
                    "Projection becomes the geometric heart of least squares."
                ),
                "why": "Once you see projection, 'best fit' stops being a formula and becomes a picture.",
            },
            {
                "title": "Orthogonality, Gram–Schmidt, least squares",
                "learn": (
                    "You'll learn to build orthonormal bases, project onto them cleanly, "
                    "and solve overdetermined systems the honest way — as closest points in a subspace."
                ),
                "why": "This is where LA and FoML shake hands on regression.",
            },
            {
                "title": "Eigenvalues, PSD/PD, and spectral decomposition",
                "learn": (
                    "You'll find the special directions a matrix only stretches (eigenvectors), "
                    "and why positive-definite matrices show up as 'nice' curvatures in optimization."
                ),
                "why": "Eigen is how PCA, stability, and quadratic forms all speak the same language.",
            },
            {
                "title": "SVD, PCA, and classifiers as geometry",
                "learn": (
                    "You'll learn SVD as the ultimate factorization — every matrix factors into rotations "
                    "and a stretch — and PCA as 'keep the biggest singular directions.'"
                ),
                "why": "This chapter is the payoff: data compression and feature discovery from pure linear algebra.",
            },
            {
                "title": "Optimization — gradients, directional derivatives, descent",
                "learn": (
                    "You'll formulate 'find the best parameters' as an optimization problem, "
                    "read the gradient as steepest ascent, and take steps downhill with gradient descent."
                ),
                "why": "Training a model is just this loop, over and over, with better step rules.",
            },
        ],
    },
    {
        "code": "MNI",
        "full": "Measurements & Instrumentation",
        "credits": "4 cr (with lab)",
        "exam": "Wed 25 Nov",
        "hook": (
            "How the physical world becomes a number on a screen — and how you know whether that number "
            "is trustworthy enough to act on."
        ),
        "chapters": [
            {
                "title": "Errors, static characteristics, and what 'good' means",
                "learn": (
                    "You'll nail accuracy vs precision vs resolution, learn how instruments are specified, "
                    "and fit calibration curves with least squares so the lab plot means something."
                ),
                "why": "Without this, every sensor chapter is just a datasheet with feelings.",
            },
            {
                "title": "Bridges — Wheatstone and the AC family",
                "learn": (
                    "You'll learn why a balanced bridge nulls out unknowns beautifully, "
                    "and meet Maxwell, Hay, Schering, De Sauty, and Wien for L and C measurement."
                ),
                "why": "Bridges are the classic 'measure by comparison' trick — still on endsem papers for a reason.",
            },
            {
                "title": "Temperature, strain, pressure, flow, and level",
                "learn": (
                    "You'll walk through RTDs, thermistors, thermocouples, strain gauges, manometers, "
                    "and flow sensors — what each senses, how the signal is born, and where it fails."
                ),
                "why": "This is the catalog of industrial sensing; exam problems pick one and ask you to reason.",
            },
            {
                "title": "Inductive and capacitive transducers, LVDT, piezo",
                "learn": (
                    "You'll see displacement and force turn into inductance or capacitance changes, "
                    "how an LVDT uses magnetic coupling as a ruler, and how piezo crystals make charge from stress."
                ),
                "why": "These are the 'contactless / dynamic' cousins of the resistive sensors.",
            },
            {
                "title": "ADC, DAC, and signal conditioning",
                "learn": (
                    "You'll learn how an analog voltage becomes bits (and back), why dual-slope ADCs "
                    "reject noise, and how amplifiers and filters prepare a sensor for digitization."
                ),
                "why": "The sensor is useless until the chain from transducer to conditioner to converter is clear.",
            },
            {
                "title": "Instruments on the bench — CRO, Q-meter, meters, IEEE-488",
                "learn": (
                    "You'll meet the CRO as a time-domain window, Q-meter and resonance for component quality, "
                    "instrument transformers, energy and power-factor meters, and how instruments talk on a bus."
                ),
                "why": "This is the 'what's on the lab bench and why' chapter — definitions matter on papers.",
            },
        ],
    },
    {
        "code": "EMFT",
        "full": "Electromagnetic Fields",
        "credits": "4 cr",
        "exam": "Thu 26 Nov",
        "hook": (
            "From static charges to traveling waves — the physics that makes antennas, "
            "transmission lines, and wireless anything possible."
        ),
        "chapters": [
            {
                "title": "Vector calculus in the right coordinates",
                "learn": (
                    "You'll get fluent in Cartesian / cylindrical / spherical, and in gradient, "
                    "divergence, curl, and Laplacian — the operators Maxwell's equations are written in."
                ),
                "why": "Wrong coordinates = wrong integral. This chapter saves every later numerical.",
            },
            {
                "title": "Electrostatics — Coulomb, Gauss, potential, work",
                "learn": (
                    "You'll compute E and V for wires, rings, discs, and spheres, use Gauss when symmetry "
                    "is your friend, and meet the dipole as the simplest 'interesting' charge pattern."
                ),
                "why": "This is where fields stop being arrows on a slide and become things you can calculate.",
            },
            {
                "title": "Magnetostatics — Biot–Savart, Ampere, vector potential",
                "learn": (
                    "You'll learn how steady currents create B, when Ampere's law is the shortcut, "
                    "and how magnetic flux and vector potential set up Faraday later."
                ),
                "why": "Motors, inductors, and transformers all sit on this foundation.",
            },
            {
                "title": "Maxwell, Faraday, displacement current",
                "learn": (
                    "You'll close the loop: Faraday/Lenz for induced E, displacement current for changing E "
                    "producing B, and Maxwell's equations in integral and point form — static and dynamic."
                ),
                "why": "This is the moment electricity and magnetism become one theory.",
            },
            {
                "title": "Uniform plane waves and energy flow",
                "learn": (
                    "You'll derive the wave equation, meet intrinsic impedance, and watch sinusoidal fields "
                    "propagate — including in conducting media. Poynting tells you where the energy goes."
                ),
                "why": "Radio, optics, and microwave links all start as plane-wave stories.",
            },
            {
                "title": "Reflection, boundaries, SWR (beyond the circulated sheet)",
                "learn": (
                    "You'll see what happens when a wave hits a boundary — reflection coefficient, "
                    "standing waves, and why VSWR shows up in every RF conversation."
                ),
                "why": "Useful even if the short syllabus stops earlier — it's the natural next picture.",
            },
        ],
    },
    {
        "code": "ACD",
        "full": "Analog Circuit Design",
        "credits": "4 cr (with lab)",
        "exam": "Fri 27 Nov",
        "hook": (
            "The op-amp as a Swiss Army knife: amplifiers, filters, oscillators, timers, "
            "and the nonlinear tricks that turn a triangle into a square."
        ),
        "chapters": [
            {
                "title": "Ideal op-amp configs — inverting, non-inverting, differential",
                "learn": (
                    "You'll master virtual ground, closed-loop gain, and the difference between "
                    "inverting and non-inverting behavior — then extend to differential and instrumentation amps."
                ),
                "why": "Almost every later circuit is one of these with a clever feedback network.",
            },
            {
                "title": "Real 741 behavior — offset, CMRR, slew, bandwidth",
                "learn": (
                    "You'll learn why real chips aren't ideal: input offset, common-mode rejection, "
                    "slew-rate limits on fast edges, and the gain–bandwidth tradeoff."
                ),
                "why": "Exam questions love 'it worked on paper — why is the lab waveform ugly?'",
            },
            {
                "title": "Linear apps — summing, integrator, differentiator, V/I",
                "learn": (
                    "You'll build summers, integrators (the RC that remembers), differentiators, "
                    "and converters between voltage and current — the linear toolbox."
                ),
                "why": "Integrators and summers are the DNA of filters and waveform generators.",
            },
            {
                "title": "Nonlinear — Schmitt, clippers, rectifiers, log/antilog",
                "learn": (
                    "You'll cross into comparison and shaping: hysteresis thresholds, window detectors, "
                    "precision half/full-wave rectifiers, and log circuits that multiply by adding."
                ),
                "why": "This is where op-amps stop being 'linear amplifiers' and start being decision machines.",
            },
            {
                "title": "Active filters — LPF, HPF, band-pass, band-stop",
                "learn": (
                    "You'll design Butterworth and Sallen–Key stages, multiple-feedback band-pass filters, "
                    "and see how poles on the s-plane become roll-off on a Bode plot."
                ),
                "why": "Filters are how noisy sensor worlds become clean signal worlds.",
            },
            {
                "title": "Oscillators, 555, regulators, PLL",
                "learn": (
                    "You'll meet RC phase-shift and Wien-bridge oscillators, square/triangular generators, "
                    "the 555 timer, series regulators, and PLL as a frequency lock loop."
                ),
                "why": "Clocks, tones, and power rails — the circuits that make other circuits run.",
            },
        ],
    },
    {
        "code": "SnS",
        "full": "Signals and Systems",
        "credits": "4 cr (with lab)",
        "exam": "Sat 28 Nov",
        "hook": (
            "Every waveform you'll ever meet — audio, radio, sensor, control — is a signal. "
            "This course teaches you the transforms that make hard problems easy."
        ),
        "chapters": [
            {
                "title": "Signals — energy, power, shifts, impulse and step",
                "learn": (
                    "You'll classify signals, stretch and shift them, and meet the impulse and step — "
                    "the two special functions that unlock every LTI story."
                ),
                "why": "If you can't sketch x(at − b), the rest of the course fights you.",
            },
            {
                "title": "Systems — linearity, time-invariance, causality, stability",
                "learn": (
                    "You'll test whether a system is LTI, causal, memoryless, or BIBO stable — "
                    "and learn why those checkboxes decide which tools you're allowed to use."
                ),
                "why": "Properties are not trivia; they are the admission ticket to convolution and transforms.",
            },
            {
                "title": "LTI systems and convolution",
                "learn": (
                    "You'll learn that any LTI system is completely known by its impulse response, "
                    "and that convolution is how that response 'smears' the input into the output."
                ),
                "why": "This is the central idea of the entire course — everything else is a transform of it.",
            },
            {
                "title": "Fourier series and Fourier transform (CT and DT)",
                "learn": (
                    "You'll decompose periodic signals into harmonics (FS), aperiodic ones into continuous spectra (FT), "
                    "and meet DTFT / DTFS — plus Parseval, duality, and the time–frequency uncertainty feel."
                ),
                "why": "Frequency domain is where filtering, sampling, and modulation become obvious.",
            },
            {
                "title": "Sampling and aliasing",
                "learn": (
                    "You'll learn the Nyquist rule, why undersampling folds ghosts into your band, "
                    "and how ideal reconstruction with sincs puts continuous time back together."
                ),
                "why": "Every ADC on earth is this chapter in hardware.",
            },
            {
                "title": "Laplace transform — ROC, poles, zeros",
                "learn": (
                    "You'll extend Fourier into the s-plane, read stability and causality from pole locations, "
                    "and use initial/final value theorems as quick checks."
                ),
                "why": "Laplace is the native language of continuous LTI differential equations.",
            },
            {
                "title": "Z-transform — discrete systems on the unit circle",
                "learn": (
                    "You'll meet the discrete twin of Laplace: annular ROCs, mapping to the unit circle, "
                    "and when a causal discrete system can also be stable."
                ),
                "why": "DSP, digital control, and DT difference equations all live here.",
            },
        ],
    },
    {
        "code": "DCHD",
        "full": "Digital Circuits & Hardware Design",
        "credits": "5 cr (with lab)",
        "exam": "Mon 30 Nov",
        "hook": (
            "From bits and Boolean algebra to flip-flops, counters, and HDL — "
            "the craft of making hardware that decides and remembers."
        ),
        "chapters": [
            {
                "title": "Number systems, Boolean algebra, and gates",
                "learn": (
                    "You'll convert bases fluently, simplify with Boolean laws, and wire basic gates "
                    "into the logic that sits under every digital chip."
                ),
                "why": "This is literacy — everything sequential is just combinational logic plus memory.",
            },
            {
                "title": "Minimization — K-maps and Quine–McCluskey",
                "learn": (
                    "You'll crush SOP/POS expressions with K-maps (including 5-variable) and QM, "
                    "and learn why hazards appear when you 'optimize' without care."
                ),
                "why": "Fewer gates, fewer bugs, cleaner Verilog — minimization is practical, not ornamental.",
            },
            {
                "title": "Combinational blocks — adders, encoders, MUX, DEMUX",
                "learn": (
                    "You'll assemble arithmetic and selection: adders/subtractors, priority encoders, "
                    "decoders, multiplexers and demultiplexers — the standard MSI catalog."
                ),
                "why": "ALUs and datapaths are just these blocks glued with a plan.",
            },
            {
                "title": "Latches and flip-flops — memory that ticks",
                "learn": (
                    "You'll go from SR latch to gated SR, D latch, D and JK flip-flops, "
                    "level vs edge triggering, and master–slave as the race-fix pattern."
                ),
                "why": "Registers and counters are just clever networks of these.",
            },
            {
                "title": "Registers, shift registers, and counters",
                "learn": (
                    "You'll build SISO/SIPO/PISO/PIPO shifts, buffer registers, and counters — "
                    "including the don't-care conventions that show up on Satpute's papers."
                ),
                "why": "This is the sequential half of almost every digital exam.",
            },
            {
                "title": "FSMs, hazards, and HDL (Verilog/VHDL)",
                "learn": (
                    "You'll design Moore/Mealy machines, watch for static/dynamic hazards, "
                    "and write the same hardware in HDL — entity/architecture, processes, case ALUs."
                ),
                "why": "This is how you go from a truth table to something that synthesizes on an FPGA.",
            },
        ],
    },
]


class CuriosityPDF(FPDF):
    def __init__(self):
        super().__init__(unit="mm", format="A4")
        self.set_auto_page_break(auto=True, margin=18)
        self.add_font("Georgia", "", str(FONT_DIR / "Georgia.ttf"))
        self.add_font("Georgia", "B", str(FONT_DIR / "Georgia Bold.ttf"))
        self.add_font("Georgia", "I", str(FONT_DIR / "Georgia Italic.ttf"))
        self.add_font("Georgia", "BI", str(FONT_DIR / "Georgia Bold Italic.ttf"))
        # Arial Unicode for any leftover symbols
        self.add_font("AUni", "", str(FONT_DIR / "Arial Unicode.ttf"))

    def footer(self):
        if self.page_no() == 1:
            return
        self.set_y(-14)
        self.set_draw_color(*RULE)
        self.set_line_width(0.2)
        self.line(18, self.get_y(), 192, self.get_y())
        self.set_y(-12)
        self.set_font("Georgia", "", 8)
        self.set_text_color(*MUTED)
        self.cell(0, 6, "Sem 3 · Chapter Curiosity Guide · VNIT ECE", align="L")
        self.set_x(-40)
        self.cell(22, 6, str(self.page_no()), align="R")

    def cover(self):
        self.add_page()
        self.set_fill_color(*BAND)
        self.rect(0, 0, 210, 297, "F")
        # soft vertical accent strip
        self.set_fill_color(ACCENT[0], ACCENT[1], ACCENT[2])
        self.rect(0, 0, 6, 297, "F")

        self.set_xy(22, 52)
        self.set_font("Georgia", "", 12)
        self.set_text_color(210, 205, 198)
        self.cell(0, 8, "VNIT ECE  ·  Sem 3  ·  Endsem window")

        self.set_xy(22, 72)
        self.set_font("Georgia", "B", 32)
        self.set_text_color(250, 248, 244)
        self.multi_cell(160, 14, "What each chapter\nis going to teach you")

        self.set_xy(22, 118)
        self.set_font("Georgia", "I", 13)
        self.set_text_color(200, 195, 188)
        self.multi_cell(
            160,
            7,
            "A curiosity map — not a crash course.\n"
            "Read one subject before you open notes.\n"
            "Each chapter says what you'll walk away knowing.",
        )

        self.set_xy(22, 168)
        self.set_draw_color(ACCENT[0], ACCENT[1], ACCENT[2])
        self.set_line_width(0.6)
        self.line(22, 168, 90, 168)

        self.set_xy(22, 178)
        self.set_font("Georgia", "", 11)
        self.set_text_color(210, 205, 198)
        lines = [
            "FoML  ·  Linear Algebra  ·  MNI",
            "EMFT  ·  ACD  ·  Signals & Systems  ·  DCHD",
        ]
        for line in lines:
            self.cell(0, 7, line, ln=1)
            self.set_x(22)

        self.set_xy(22, 250)
        self.set_font("Georgia", "", 10)
        self.set_text_color(160, 155, 148)
        self.cell(0, 6, "Built from your vault syllabus · Nov 2026")

    def how_to(self):
        self.add_page()
        self._page_title("How to use this")
        self.set_font("Georgia", "", 11)
        self.set_text_color(*INK)
        body = (
            "This is not a formula sheet and not a summary of proofs. "
            "It is a sales pitch for each chapter — written so that when you sit down to study, "
            "you already know what the payoff is supposed to feel like.\n\n"
            "Suggested use: pick tomorrow's subject, read its two pages here (five minutes), "
            "then open the cold summary sheet or crash course. "
            "If a chapter intro does not make you slightly curious, skip the deep dive "
            "and come back after the neighboring chapter — the hooks are ordered so each one unlocks the next."
        )
        self.multi_cell(174, 6.2, body)
        self.ln(6)
        self.set_font("Georgia", "B", 11)
        self.set_text_color(*ACCENT)
        self.cell(0, 7, "Subjects in endsem order", ln=1)
        self.set_font("Georgia", "", 10)
        self.set_text_color(*INK)
        for s in SUBJECTS:
            self.cell(0, 6, f"{s['exam']}  —  {s['code']}  ·  {s['full']}  ({s['credits']})", ln=1)

    def _page_title(self, title: str):
        self.set_font("Georgia", "B", 22)
        self.set_text_color(*INK)
        self.cell(0, 12, title, ln=1)
        self.set_draw_color(*ACCENT)
        self.set_line_width(0.8)
        y = self.get_y()
        self.line(18, y, 55, y)
        self.ln(8)

    def subject_section(self, subject: dict):
        self.add_page()
        # header band
        self.set_fill_color(*BAND)
        self.rect(0, 0, 210, 42, "F")
        self.set_fill_color(*ACCENT)
        self.rect(0, 0, 6, 42, "F")

        self.set_xy(18, 12)
        self.set_font("Georgia", "", 10)
        self.set_text_color(180, 175, 168)
        self.cell(0, 5, f"{subject['exam']}  ·  {subject['credits']}")

        self.set_xy(18, 20)
        self.set_font("Georgia", "B", 20)
        self.set_text_color(250, 248, 244)
        self.cell(0, 10, subject["code"])

        self.set_xy(50, 22)
        self.set_font("Georgia", "", 12)
        self.set_text_color(210, 205, 198)
        self.cell(0, 8, subject["full"])

        self.set_y(50)
        self.set_font("Georgia", "I", 11)
        self.set_text_color(*MUTED)
        self.multi_cell(174, 6, subject["hook"])
        self.ln(4)

        for i, ch in enumerate(subject["chapters"], start=1):
            # keep chapters from orphaning title at page bottom
            if self.get_y() > 250:
                self.add_page()
                self.set_font("Georgia", "B", 10)
                self.set_text_color(*MUTED)
                self.cell(0, 6, f"{subject['code']}  ·  continued", ln=1)
                self.ln(2)

            self.set_font("Georgia", "B", 12)
            self.set_text_color(*ACCENT)
            self.cell(0, 7, f"{i}.  {ch['title']}", ln=1)

            self.set_font("Georgia", "", 10.5)
            self.set_text_color(*INK)
            self.multi_cell(174, 5.6, ch["learn"])
            self.ln(1)

            self.set_font("Georgia", "I", 9.5)
            self.set_text_color(*MUTED)
            self.multi_cell(174, 5.2, f"Why it matters:  {ch['why']}")
            self.ln(4)

            self.set_draw_color(*RULE)
            self.set_line_width(0.2)
            self.line(18, self.get_y(), 192, self.get_y())
            self.ln(4)


def main():
    pdf = CuriosityPDF()
    pdf.set_margins(18, 16, 18)
    pdf.cover()
    pdf.how_to()
    for subject in SUBJECTS:
        pdf.subject_section(subject)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(OUT))
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes, {pdf.page_no()} pages)")


if __name__ == "__main__":
    main()
