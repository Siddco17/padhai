---
tags: [course, course/dsp, hub]
aliases: [DSP, ECL304, Digital Signal Processing]
code: ECL304
credits: 3
ltp: 3-0-2
---

# Digital Signal Processing

Log: [[sem4/05-dsp/SESSION|SESSION]] · Lab: [[DSP Lab]] · Syllabus: [[sem4/05-dsp/notes/syllabus|syllabus]]

**4-credit course** (this hub is the 3-credit theory; the lab is the other credit). Prerequisite: [[Signals and Systems]] (ECL211). No tutorial hour. The lab and the problem folder have to do that job.

## Units

1. Discrete-time signals and systems, as a continuation of the SnS discrete half
2. DFT and filtering long sequences with it. Radix-2, radix-3, and radix-4 FFT. Goertzel. Chirp-z. Quantization in the DFT.
3. Structures: direct, cascade, lattice, frequency-sampling, state space. Roundoff.
4. FIR design: linear-phase response, low/high/band/stop, optimal linear-phase, minimum-phase
5. IIR design: derivatives, impulse-invariant, bilinear. Butterworth, Chebyshev, inverse Chebyshev, elliptic. Spectral transformations. Finite word length.
6. Spectrum: energy density, autocorrelation, periodogram-style DFT estimates, one parametric and one nonparametric method

## Do this semester

- [ ] Hand FFT, N = 8, radix-2, before the lab on FFT algorithms.
- [ ] One FIR and one IIR designed on paper (specs → order → coefficients → check the response), then the same pair in the lab.
- [ ] The eight experiments on [[DSP Lab]], including the kit experiment if the TMS boards are still in the lab.
- [ ] After the DFT chapter, attempt the two mids already on disk: `sem3/_inbox/pyqs-other/ECL304_DSP_Mid_Feb2024.pdf` and `ECL304_DSP_Mid_May2024.pdf`. No endsem paper is filed.

## Books

Oppenheim and Schafer, *Discrete-Time Signal Processing*, 3rd ed. Proakis and Manolakis for algorithms. Mitra, *Digital Signal Processing: A Computer-Based Approach*, for the structures and the lab-style work.

## Traps

Linear convolution vs circular convolution. Using the continuous-time filter formulas without the bilinear frequency warping. Designing an IIR and forgetting the word-length section, which is an explicit outcome. Calling every FFT a radix-2.
