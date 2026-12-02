---
tags: [course/acd, endsem]
aliases: [ACD one day, ACD blocks]
---

# ACD endsem — one-day numerical blocks

Fri 27 Nov, 2–5 pm, Slot F. The 10 Nov list runs through Schmitt, log/antilog, Wien, square/triangular, filters, 555, PLL, and the 723 on top of the op-amp core. These blocks are the numerical paper only: what the question is asking, the formulas with every symbol, the PYQs worked in full, then the same shape to practise.

Open in this order. Each file is one sitting.

| Order | Block | Endsem marks | Time |
|---|---|---|---|
| 1 | [[sem3/05-acd/notes/endsem-blocks/01-opamp-linear-and-params\|Op-amp linear + parameters]] | about 28 across April 2021 and May 2026; every mid | 3 h |
| 2 | [[sem3/05-acd/notes/endsem-blocks/02-diff-pair-and-mirror\|Diff pair and current mirror]] | about 18 on endsems, heavy on March 2022 mid | 2 h |
| 3 | [[sem3/05-acd/notes/endsem-blocks/03-schmitt-nonlinear\|Schmitt and nonlinear]] | about 16 on May 2026 Q2 alone | 1.5 h |
| 4 | [[sem3/05-acd/notes/endsem-blocks/04-oscillators-and-555\|Oscillators and 555]] | about 18 (square, Wien/RC, 555) | 1.5 h |
| 5 | [[sem3/05-acd/notes/endsem-blocks/05-active-filters\|Active filters]] | about 12 (Butterworth design repeats) | 1 h |
| 6 | [[sem3/05-acd/notes/endsem-blocks/06-regulator-dac-pll\|Regulator, DAC, PLL]] | about 10 | 45 min |

![[sem3/05-acd/notes/endsem-blocks/figures/weightage.svg]]

The count is two ECL308 endsems: April 2021 (35 marks, 1.5 h) and May 2026 (50 marks, 3 h), plus the March 2022 mid (25) and September 2026 mid (30). May 2026 reuses the April 2021 Butterworth and square-wave design almost verbatim. That is why blocks 4 and 5 stay high even though the mid never saw them.

## If the day is only six hours

1. Linear: inverting/non-inverting/difference, slew 60 µs, GBW product, practical integrator, CMRR output.
2. Diff pair: tail $I_T=(|V_{EE}|-0.7)/R_E$, split in half, one mirror current.
3. Schmitt: draw it, $\beta$, thresholds, then the square-wave formula with $\beta=1/2$.
4. Butterworth: $n=3$ for the 1 kHz / 4 kHz / 35 dB spec, scale the table.
5. 555 astable: $f=1.44/((R_A+2R_B)C)$, and the RC phase-shift $C$ at 15 kHz.

Leave the twin-T derivation, the MFB component hunt, and the PLL lock-range formulas.

## Constants, in the margin before you start

$$
V_{BE}=0.7\,\mathrm{V},\qquad V_T=26\,\mathrm{mV},\qquad
\text{741 slew}\approx 0.5\,\mathrm{V/\mu s},\qquad
\text{741 UGB}\approx 1\,\mathrm{MHz}
$$

$$
\mathrm{CMRR}_{\mathrm{dB}}=20\log_{10}\frac{A_d}{A_{cm}},\qquad
v_o=A_d\,v_d+A_{cm}\,v_{cm}
$$

$$
v_d=v_1-v_2,\qquad v_{cm}=\frac{v_1+v_2}{2}
$$

- Virtual short ($v_+=v_-$) only while feedback is negative and the output is off the rails.
- A printed “0.5 V/µs” wants $\Delta V$ in volts and $t$ in microseconds.
- $\mathrm{CMRR}=100\,\mathrm{dB}$ means $A_d/A_{cm}=10^5$, not 100.

## Papers these blocks use

- April 2021 endsem, 35 marks, 1.5 h: `resources/pyqs/Endsem_2021.pdf`
- May 2026 endsem, 50 marks, 3 h: `resources/pyqs/ECL308_End_May2026.jpg`
- March 2022 mid, 25 marks: `resources/pyqs/MST_2022.pdf`
- September 2026 mid, 30 marks: `resources/pyqs/MST_2026_Sep_p1.jpg`, `MST_2026_Sep_p2.jpg`
- February 2024 mid: `resources/pyqs/ECL308_Mid_Feb2024.pdf` (scan)

Longer reference, teaching order: [[sem3/05-acd/notes/summary-sheet|summary sheet]], [[sem3/05-acd/notes/crash-course|crash course]] (linear half), and `study-guide/ACD-Study-Guide.html`.
