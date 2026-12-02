---
tags: [course, course/acd, hub]
aliases: [Analog Circuit Design, ECL308]
code: ECL308
credits: 3
ltp: 3-0-2
---

# Analog Circuit Design

Log: [[sem3/05-acd/SESSION|SESSION]] · Lab: [[ACD Lab]] · Drive: [folder](https://drive.google.com/drive/folders/154n9V_zCdaGecmnv_xYrHYrXDTcHCZrz)

EE + EDC barely passed → patch [[KVL and KCL]] / [[Thevenin and Norton]] before each new topic. Prof Pradnya Ghare, Section A.

## Endsem

Fri 27 Nov, Slot F, 2:00–5:00 pm. Cold read: [[sem3/05-acd/notes/summary-sheet|summary sheet]]. One-day numerical blocks (highest weightage first): [[sem3/05-acd/notes/endsem-blocks/00-one-day|endsem blocks]]. Section list adds Schmitt, log/antilog, Wien, square/triangular, 555, and PLL on top of the op-amp core. Study guide: [PDF](study-guide/ACD-Study-Guide.pdf) · [HTML](study-guide/ACD-Study-Guide.html) · [drills](study-guide/acd-interactive.html). Drill `resources/pyqs/Endsem_2021.pdf` (ECL308, April 2021, 35 marks). Index: [[sem3/_meta/endsem-syllabus|endsem syllabus]].

## Mid 2026 — 9/30

Paper: [[sem3/05-acd/notes/midsem-2026|September 2026]]. Redo ideal op-amp first, then GBW/CMRR and the integrator, then the BJT operating-point question.

Crash (pre-mid, still the formula bank): [[sem3/05-acd/notes/midsem-map|map]] · [[sem3/05-acd/notes/midsem-formulas|formulas]] · [[sem3/05-acd/notes/crash-course|crash-course]]

## Units

1. Configurations — [[Inverting and non-inverting]], differential, [[Virtual ground]]
2. 741 parameters — offset, CMRR, slew, bandwidth
3. Linear apps — summing, instrumentation, [[Integrator]], V/I
4. Nonlinear — comparators, [[Schmitt trigger]], clippers, multivibrators, log/antilog
5. [[Active filters]] — Butterworth, Sallen-Key LPF/HPF, band-pass, multiple feedback
6. Oscillators, ADC/DAC, [[555 timer]], PLL, 723

## Quiz & Post-Mid Focus (Nov 2026)

- **ACD Quiz (Wednesday, 4 Nov 2026)**:
  - **Non-linear op-amp applications**: Comparators, [[Schmitt trigger]] (threshold voltages $V_{UT}, V_{LT}$ & hysteresis $V_H$), window detectors ($V_L < V_{in} < V_H$), active clippers, clampers, voltage limiters (Zener-based).
  - **Precision Rectifiers**: Precision half-wave (superdiode) and precision full-wave rectifier (absolute value circuit).
  - **Multivibrators using Op-Amps**: Astable multivibrator (square wave relaxation oscillator with frequency $f = \frac{1}{2RC \ln(\frac{1+\beta}{1-\beta})}$) and Monostable multivibrator (one-shot).
  - **Waveform Generators**: Triangular wave generator via Schmitt trigger + Integrator loop.
  - **Active Filters**: 1st & 2nd order HPF/LPF derivations, band-pass, multiple feedback (MFB) filter.
  - **MNI Op-Amp Overlap (Crucial)**: Bridge amplifiers, differential loading effect, and high-CMRR 3-op-amp instrumentation amplifiers.

## Five patterns (cold)

[[Inverting and non-inverting]] · [[Schmitt trigger]] · [[Integrator]] · 2nd-order [[Active filters]] · [[555 timer]] astable

## Concepts

- [[Thevenin and Norton]] · [[Ideal op-amp]] · [[Virtual ground]]
- [[Inverting and non-inverting]] · [[Integrator]] · [[Schmitt trigger]]
- [[Active filters]] · [[555 timer]]

## Books

Gaikwad primary. Sedra/Smith selective.

## Traps

Ignoring virtual-ground conditions. Filter algebra. Lab without calculated resistor values.
