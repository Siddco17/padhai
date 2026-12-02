# Endsem — dates, syllabus, notes, PYQs

Last Beeper sync: **17 Nov 2026**. Schedule lives in [[sem3/_meta/endsem-study-plan|the study plan]].

## When

Source: `sem3/_inbox/notices/UG-PG-Higher-Sem_Timetable_MID-SEM_END-SEM_RE-Winter26.pdf` (Announcements 2nd year, 28 Aug 2026). Notice Exam/W-26/149, dated 25 Aug 2026. Higher-semester B.Tech., 3rd semester included.

Endsem is **2:00–5:00 pm**. Re-exam window is in the same PDF.

| Slot | Endsem | Re-exam | Course |
|---|---|---|---|
| A | Fri 20 Nov, 2–5 pm | Mon 14 Dec, 9 am–12 noon | **FoML** (locked 16 Nov). |
| B | Sat 21 Nov, 2–5 pm | Mon 14 Dec, 2–5 pm | Same. Slot A/B are empty on the weekly ECE grid. |
| C | Mon 23 Nov, 2–5 pm | Tue 15 Dec, 9 am–12 noon | **Linear Algebra.** Midsem paper was Slot C. |
| D | Wed 25 Nov, 2–5 pm | Tue 15 Dec, 2–5 pm | **MNI.** Class grid slot. |
| E | Thu 26 Nov, 2–5 pm | Wed 16 Dec, 9 am–12 noon | **EMFT.** Midsem paper was Slot E. |
| F | Fri 27 Nov, 2–5 pm | Wed 16 Dec, 2–5 pm | **ACD.** Midsem paper was Slot F. |
| G | Sat 28 Nov, 2–5 pm | Thu 17 Dec, 9 am–12 noon | **Signals & Systems.** Class grid slot. |
| H | Mon 30 Nov, 2–5 pm | Thu 17 Dec, 2–5 pm | **DCHD.** Class grid slot. |

Tue 24 Nov is Guru Nanak Jayanti (no paper). Sun 22 Nov and Sun 29 Nov are the buffer days already in the study plan.

C, E, and F are fixed by the September papers plus the weekly grid (`sem3/05-acd/resources/notes/Timetable.jpg`). D, G, and H are that same grid: MNI is always D, SnS always G, DCHD always H.

## Syllabus that went around the section

`sem3/_inbox/notices/Endsem_Syllabus_2026-11-10.pdf`. Anudeep, SECTION A-Official, 10 Nov 2026, 14:10. Five pages, made 8 Nov. It covers ACD, DCHD, SnS, EMFT, and LA. **MNI and FoML are not on it.**

### ACD

DC and AC analysis, input/output configurations, gain, slew rate, differentiator, integrator, current mirror, constant-current bias, CMRR, instrumentation amplifier, unity-gain follower, frequency response, feedback. Non-linear: comparator, Schmitt trigger, voltage limiters, window detector, active clippers, clampers, half-wave and full-wave rectifiers, log and antilog. Oscillators: RC phase shift, Wien bridge, square and triangular generators. Filters: low-pass, high-pass, band-pass, band-stop, multiple-feedback band-pass. Series regulator, low-voltage regulator, 555 timer, PLL.

### DCHD

Number conversions, Boolean algebra, gates, K-maps (SOP/POS, including 5-variable), Quine–McCluskey, hazards. Adders and subtractors, encoders, decoders, priority encoder, MUX, DEMUX. Sequential: SR latch, gated SR, level and edge triggering, D latch, D and JK flip-flops, master-slave. Buffer register, shift registers (SISO, SIPO, PISO, PIPO), counters, Verilog.

### Signals & Systems

Energy and power, transformations, step and impulse, periodic and complex exponential signals, system properties, CT and DT convolution and its properties. CTFS, DTFS, CTFS properties, CTFT and examples, duality, multiplication and convolution properties, time-frequency uncertainty (Gaussian). DTFT definition, calculations, linearity, shifts, convolution, Parseval. How FS, FT, DFS, and DFT relate. LTI systems, phase delay and group delay, FIR and IIR. Laplace: ROC, poles and zeros, properties, initial and final value. Z-transform, unit-circle mapping, ROC. Sampling theorem, aliasing, reconstruction.

### EMFT

Coordinates, line/surface/volume integrals, del, divergence, curl, Laplacian, Stokes. Coulomb, uniform charge on wire, ring, disc, hollow sphere, solid sphere. Potential for line, surface, and volume charge. Dipole and work. Biot–Savart, Ampere, flux density, magnetic vector potential. Faraday, Lenz. Maxwell integral and point form, displacement current, static-field Maxwell. Wave equation, intrinsic impedance, sinusoidal time-varying fields, propagation in a conducting medium.

The sheet stops before reflection coefficient and SWR. Those are still in the study-plan EMFT block; they are not on this list.

### Linear Algebra

Column vectors, Gaussian elimination, inverse. Four fundamental subspaces and dimension. Linear maps (reflection, rotation, projection), orthogonality, projection matrix, least squares as projection, systems of equations. Eigenvalues, PSD and PD, Gram–Schmidt, eigenvalue decomposition, SVD, PCA, classifiers, optimization, gradient descent, directional derivative.

## Notes in the chats

**MNI, 3 Nov, SECTION A-Official (Anudeep, forwarded).** Lecture PDFs and decks, plus handwritten pages. Topics in that drop:

- Transducer fundamentals and error analysis
- Magnetic circuits, inductive and capacitive transducers
- Temperature: RTD, thermistor, thermocouple, plus a numericals PDF
- Strain gauge, pressure, U-tube manometer, flow
- Piezoelectric transducer (voltage sensitivity, \(F = AE\,\Delta\ell/\ell\), \(q = dF\))
- ADC, DAC, dual-slope ADC
- CRO, Q-meter, resonance
- Radiation pyrometer
- IEEE-488, instrument transformers, single-phase dynamometer power-factor meter, induction energy meter

A handwritten index with that drop lists slide numbers: instrument transformer 6, 1φ dynamometer 2 (diagram), induction energy meter 7 (diagram), IEEE-488 17, 3, 14.

Many of the same PDFs are already under `sem3/06-mni/resources/` from the October ingest (strain gauge, pressure, ADC, RTD numericals, piezo, dual-slope).

**FoML.** Thrishanth, Students Official, 17 Nov: “Reference for studying SVM” — handwritten Bishop *PRML* page map (pg 226–331 SVM; Appendix E 707–710 KKT) plus the full Bishop PDF and Boyd/Vandenberghe *Convex Optimization*. Filed: `sem3/07-fundamentals-of-ml/resources/20261117T054709Z_eb38c07c_SVM_reference.jpg`, `sem3/07-fundamentals-of-ml/resources/books/Bishop_PRML_2006.pdf` (Boyd already under LA books; WhatsApp `bv_cvxbook.pdf` was a duplicate). Manish, 15 Nov: for solved problems search `"<topic> midterm solution site:.edu"` (MIT/Stanford/CMU). Manish, 16 Nov: offered an extra class on 17 Nov; no follow-up PDF. Numerical core is still the 2 Sep line: probability, Bayes, LA, eigenvalues, linear regression, decision trees, logistic regression.

**LA quiz — Thu 19 Nov, 11:00 am.** Srushti, VNIT ECE 29', 16 Nov 17:43.

**DCHD quiz — Thu 19 Nov, 2–3 pm (section plan).** Thrishanth floated the poll; Students Official locked 19 Nov so people off-campus later can still sit it, and chose 2–3 pm so Slot A (FoML Fri 20) has evening prep. CRs messaged Satpute on ECLA 201 DCHD asking if that works; treat **19 Nov 2–3 pm** as the working time until he rejects it. Earlier 30 Nov 6–7 pm ask is dead.

**Semester lectures done.** Thrishanth, VNIT ECE 29', 17 Nov 10:06: “All lectures for this semester are completed.”

**W26 course feedback (mandatory).** Notices in `sem3/_inbox/notices/` (Students Official + Announcements, 13–16 Nov). Reminder still pinging Announcements on 17 Nov.

**ACD typeset notes.** Atharva → `sem3/05-acd/resources/20261117T054851Z_1b84c6d1_ECL308 Analog Circuit Design - Typeset.pdf` (ECL308).

**DCHD lab notice, 24 Oct.** Satpute posted a sheet captioned “End Sem Lab Exam Schedule.” The sheet is the ECL216 **backlog** lab, batches S1–S4, 2–6 Nov, 2:00–4:00 pm. Those dates have passed. It is not the regular ECLA201 theory paper.

## PYQs worth opening

| Course | File | What it actually is |
|---|---|---|
| SnS | `sem3/03-sns/problems/` | Solved VNIT endsems: Nov 2022 (50 marks), 2020–21, Nov 2023 pieces. Start at [[sem3/03-sns/problems/INDEX\|the index]]. |
| SnS | `sem3/03-sns/resources/pyqs/PYQ_W24_End_SNS_EEL202.pdf` | EE dept, EEL202, Dec 2024, Slot H, 55 marks, 3 h, all compulsory. Convolution theorem, Z vs DTFT, stability of \((1/2)^n u[n]\) by Laplace and Z, ROC shape, DTFT of \(\delta[n]+2\delta[n-1]+\delta[n-2]\), sampling a 5 kHz signal, Dirichlet and the integration property, LPF \(h(t)=e^{-2t}u(t)\), Z of \(-a^n u[-n-1]\), DT convolution sum and CT convolution integral. Q6 is a state-transition matrix; that is EE network/control, skip it if it was not taught. |
| SnS | `SNS_PYQs.pdf` in the same folder | Sept and Oct 2022 sessionals plus the Nov 2022 endsem (text extract matches the problem sheets). |
| ACD | `sem3/05-acd/resources/pyqs/Endsem_2021.pdf` | ECE ECL308, April 2021, Slot G, 35 marks, 1.5 h. Current mirror \(I_{C4}\), differential pair \(V_o\) and gain, slew rate 0.5 V/µs from −15 V to +15 V, non-inverting gain 50 with 10 kHz bandwidth asked up to 20 kHz, open-resistor cases, circuit whose output is a product of two inputs, 4-bit counting ADC, Wien/RC oscillator at 15 kHz, Butterworth low-pass (3 dB below 1 kHz, 35 dB above 4 kHz), PLL for FM detection, square wave adjustable 5–20 kHz. |
| MNI | `sem3/06-mni/resources/pyqs/MI_PYQs.pdf` | ECE **ECL204** endsem **re-exam, Dec 2022**, 60 marks, 3 h. Second-order sensor (\(\omega_n=40\), \(\zeta=0.1\)) on a 3-tone force; thermometer \(\tau=0.75\) min on a 1 °C/min ramp; Wheatstone quarter/half/full bridge; loading of a zero-order instrument; Schering bridge; thermistor in a quarter bridge; quadratic regression; thermistor deflection bridge 0–50 °C; capacitive level transducer in a deflection bridge. |
| MNI | `PYQ_W23_End_MNI_EEL201.pdf`, `PYQ_W24_End_MNI_EEL201.pdf` | **Not MNI.** Both are EEE **Network Theory** (EEL201), W2023 Slot F and W2024 Slot F. Duals, graph theory, Thevenin, ABCD parameters. Do not revise MNI from these. |
| EMFT | `sem3/04-emft/resources/pyqs/EMFT_PYQs.pdf` | ECL305. Feb 2023 mid is electrostatics only. The May 2023 pages are the wave half: Biot–Savart element, Ampere and \(J\), induced voltage on a sliding bar, displacement current, dielectric boundary at \(z=0\), propagation in distilled water and freshwater, Poynting, uniform plane wave at 300 MHz. |
| DCHD | `sem3/02-dchd/resources/pyqs/` | `DCHD 22-23.pdf` is a **midsem** (conversions, NAND locker, shift-register waveform, lock-free counter, decoder/MUX). `DCHD 23-24.pdf` and `DCHD 25.pdf` are scans; no text layer. |
| LA, FoML | `resources/pyqs/` in each course | September 2026 midsem photos only. No endsem paper in the vault or in the chats searched. |

## What is still missing

- Satpute’s explicit OK on DCHD quiz 19 Nov 2–3 pm (section is already treating it as locked).
- An ECE (not EEE) MNI endsem newer than the Dec 2022 re-exam.
- LA and FoML endsem PYQs.
