# Sem 4 — things to do

**Hub:** [[sem4/Sem 4|Sem 4]] · Pulled from `Coursebook.pdf`. Boxes stay open until the work exists in the folder.

## Before registration closes (31 Dec 2026)

- [ ] Finish Sem 3 endsems first. This list is not a study plan for November.
- [ ] On AIMS, register the six cores: ECL307, ECL301, ECL405, ECL315, ECL304, ECP307.
- [ ] Register the 3-credit institute elective.
- [ ] Register at most one more 3-credit course from DE / OC / HM, unless AIMS shows a different cap. Read [[sem4/_meta/electives|electives]] before picking the DE.
- [ ] If ECL217 is on the Sem 3 grade card, register ECL316 (IoT minor, course 2). If it is not, leave the minor slot empty.
- [ ] Repair the four holes in [[sem4/_meta/prerequisites|prerequisites]] enough to start week 1.
- [ ] Get the books in [[sem4/_meta/books-checklist|the checklist]] that the first three weeks need: Lathi or Haykin for communication, Oppenheim & Schafer for DSP, Mazidi for the 8051, Prasad or Jordan & Balmain for antennas. Sadiku is already the EMFT book.

## ECL307 — Statistical Signal Processing

Syllabus: [[sem4/01-ssp/notes/syllabus|syllabus]]. Tutorial folder starts empty.

- [ ] Ask which ECL307 outline is live: the 4-credit page (distributions, tests, regression) or the 3-credit page (random processes, signal space, Monte Carlo).
- [ ] Descriptive statistics, axioms, conditional probability, Bayes, on paper.
- [ ] PMF/PDF and the six named distributions, plus the central limit theorem.
- [ ] Joint, marginal, conditional, covariance, correlation, multivariate normal.
- [ ] Stationarity, ergodicity, Wiener–Khinchin.
- [ ] Hypothesis tests (z, t, chi-square, ANOVA) and linear vs logistic regression.
- [ ] One tutorial problem set filed each week under `tutorial/`.

## ECL301 — Analog Communication (5 cr)

Syllabus: [[sem4/02-analog-communication/notes/syllabus|syllabus]]. Lab list: [[Analog Communication Lab]].

- [ ] Redo Fourier, convolution, energy/power, and distortionless transmission from [[Signals and Systems]] before the modulation chapter.
- [ ] AM: DSB-SC, SSB-SC, VSB, demodulation, transmitter, FDM.
- [ ] Angle: FM and PM, narrowband vs wideband, Armstrong, Foster–Seeley, PLL, stereo FM.
- [ ] Receivers: TRF vs superheterodyne, AGC, image frequency, sensitivity, selectivity.
- [ ] Pulse: sampling theorem, PAM, PWM, PPM, TDM, noise.
- [ ] Lab assignments 1–15 on the trainers named in the coursebook. Journal each one.

## ECL405 — Waveguides and Antennas

Syllabus: [[sem4/03-waveguides/notes/syllabus|syllabus]].

- [ ] Reread Maxwell in phasor form, plane waves, and normal-incidence reflection from [[EMFT]].
- [ ] Parallel-plane guides: TE, TM, TEM, attenuation, wave impedance.
- [ ] Rectangular waveguide: TE and TM, no TEM, group and phase velocity, guide wavelength.
- [ ] Transmission line: parameters, reflection, VSWR, Smith chart, single-stub match.
- [ ] One dipole: power radiated, radiation resistance. Then the antenna words (gain, directivity, HPBW, FBR).
- [ ] Two-element, broadside, end-fire, pattern multiplication, binomial, Chebyshev.
- [ ] One pass over the named antennas (Yagi, horn, patch, parabolic, helical) and what a smart antenna is.

## ECL315 — Microprocessors and microcontrollers

Syllabus: [[sem4/04-microprocessors/notes/syllabus|syllabus]]. Lab: [[Microprocessors Lab]].

- [ ] 8086: architecture, stack, interrupts, byte and string ops, bus timing.
- [ ] 8051: programming model, addressing modes, instruction set, hardware.
- [ ] C on the 8051: ports, timers, serial, interrupts.
- [ ] Interface: keyboard, LED, seven-segment, LCD, ADC, DAC, relay, stepper, DC motor, external memory, RTC.
- [ ] I2C and SPI, one design example each.
- [ ] RTOS only at the level the lectures reach. The outcome asks for the distinction, not a kernel.
- [ ] Ten experiments, assembly and C, written up the same day.

## ECL304 — Digital Signal Processing

Syllabus: [[sem4/05-dsp/notes/syllabus|syllabus]]. Lab: [[DSP Lab]].

- [ ] Discrete-time signals and systems from the SnS discrete half, then DFT as circular convolution.
- [ ] Radix-2 FFT by hand for N = 4 and N = 8. Know radix-3, radix-4, Goertzel, and chirp-z by name and use.
- [ ] FIR and IIR structures: direct, cascade, lattice, and what roundoff does.
- [ ] FIR design: window or optimal linear-phase, low/high/band/stop.
- [ ] IIR design: impulse-invariant and bilinear; Butterworth and Chebyshev at minimum.
- [ ] One nonparametric spectrum estimate and one parametric name you can define.
- [ ] Eight lab experiments, including one on the TMS kit if the lab still has it.

## ECP307 — Product workshop

Syllabus: [[sem4/06-product-workshop/notes/syllabus|syllabus]].

- [ ] Identify the bench: wires, cables, fuses, switches, relays, connectors, fasteners, heatsinks. Read color codes.
- [ ] Draw one lighting or small-signal schematic in an EDA tool with BIS/IEEE symbols.
- [ ] Test R, C, diode, BJT, FET with a multimeter.
- [ ] Soldering practice on a general-purpose PCB: iron, pump, strip, crimp, safety.
- [ ] One single-sided PCB: manual etch (ferric chloride), drill, assemble, and show it working.
- [ ] Short note on cost of that board.

## After the first week of class

- [ ] Replace “confirm the outline” items with the actual lecture list.
- [ ] File the first PYQ attempt for Analog, DSP, and Microprocessors from the papers already in `sem3/_inbox/pyqs-other/`.
- [ ] Start each `SESSION.md` log. The rows there are empty on purpose.
