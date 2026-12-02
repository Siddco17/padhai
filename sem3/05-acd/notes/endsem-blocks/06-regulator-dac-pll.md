---
tags: [course/acd, endsem]
---

# Block 6 — Regulator, DAC, PLL

About 10 marks. May 2026 Q4a (723 at +12 V, 50 mA limit) and Q5 (R-2R DAC). April 2021 Q5a is PLL for FM (explain). April 2021 Q3c is a 4-bit counting ADC — on that paper, two minutes, not on the 2026 syllabus list.

[[sem3/05-acd/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/05-acd/notes/endsem-blocks/05-active-filters|filters]].

## Summary

A series regulator compares a fraction of $V_{\mathrm{out}}$ to a reference and drives a pass transistor until they match. The 723 is that circuit on one die. An R-2R ladder turns a binary word into a weighted current or voltage; an op-amp converts the ladder current to a voltage. A PLL locks a VCO to an input; for FM the steering voltage **is** the recovered audio.

![[sem3/05-acd/notes/endsem-blocks/figures/regulator-dac-pll.svg]]

## Formulas

Series / 723 output:

$$
V_{\mathrm{out}}=V_{\mathrm{ref}}\left(1+\frac{R_2}{R_1}\right)
$$

- $R_1$ from the divider tap to ground, $R_2$ from output to the tap (non-inverting error-amp sense). Confirm pinout on the figure.
- Current limit: sense resistor $R_{sc}=0.7/I_{\mathrm{limit}}$ in series with the output (typical BJT $V_{BE}$ sense).

R-2R ladder, $n$-bit, reference $V$, feedback $R_F$ on the inverting summer:

$$
v_o=-V\cdot\frac{R_F}{R}\sum_{k=1}^{n}b_k\,2^{-k}
$$

(Exact factor depends on whether the ladder is voltage-mode or current-mode into a virtual ground — derive from the figure. For a classic current-mode R-2R into virtual ground with bit weight $V/(2^k R)$, $R_F$ sets the full-scale.)

Counting ADC: digital out $= \mathrm{round}(V_{\mathrm{in}}/\text{resolution})$, clipped to full scale.

PLL: phase detector $\to$ LPF $\to$ VCO. Lock: VCO frequency tracks input. FM detection: LPF output follows the instantaneous frequency.

## Solved PYQs

### May 2026 Q4a — +12 V, 50 mA on 723 (design)

Internal $V_{\mathrm{ref}}\approx 7.15\,\mathrm{V}$ (typical 723). Want $12\,\mathrm{V}$:

$$
12=7.15\left(1+\frac{R_2}{R_1}\right)\implies\frac{R_2}{R_1}=\frac{12}{7.15}-1=0.678.
$$

Example: $R_1=10\,\mathrm{k}\Omega$, $R_2=6.78\,\mathrm{k}\Omega$ (use $6.8\,\mathrm{k}\Omega$).

Current limit $50\,\mathrm{mA}$:

$$
R_{sc}=\frac{0.7}{0.05}=14\,\Omega.
$$

Draw the 723 with divider on the output, $R_{sc}$ in the emitter/sense path as on the datasheet figure in the paper.

### May 2026 Q5 — 4-bit R-2R, $R=10\,\mathrm{k}\Omega$, $V=10\,\mathrm{V}$, code 1000 $\to$ 6 V

MSB alone is weight $1/2$ of full scale in a standard 4-bit ladder. If full-scale toward $-V\cdot(R_F/R)$ (all bits high $\approx V\cdot R_F/R$ with the usual binary weights summing to nearly 1):

For bit 1000 (MSB), contribution is half of full-scale. Want $|v_o|=6\,\mathrm{V}$:

$$
6=\frac{V}{2}\cdot\frac{R_F}{R}=\frac{10}{2}\cdot\frac{R_F}{10\,\mathrm{k}}\implies R_F=12\,\mathrm{k}\Omega.
$$

(If their ladder definition puts MSB weight differently, re-derive from the drawn topology; the method is: write $v_o$ for code 1000, set equal to 6 V, solve $R_F$.) Draw R-2R into an inverting op-amp with that $R_F$.

### April 2021 Q3c — 4-bit counting ADC (2 marks)

Resolution $0.5\,\mathrm{V}$, input $8.2\,\mathrm{V}$. Count $=8.2/0.5=16.4$. A 4-bit counter only reaches 15 ($1111$). Output saturates at $1111$.

### April 2021 Q5a — PLL for FM (3 marks)

Explain: phase detector compares FM input to VCO; LPF averages the error into a control voltage; VCO tracks the instantaneous input frequency. That slow control voltage is the demodulated audio.

## Practice

### P1

723, $V_{\mathrm{ref}}=7.15\,\mathrm{V}$, want $5\,\mathrm{V}$. Can you use the standard boost formula?

**Answer.** $5<7.15$, so you need the low-voltage configuration (divider on the reference, or inverting sense) — not $1+R_2/R_1$ above $V_{\mathrm{ref}}$. Sketch the low-voltage 723 hookup from the notes/datasheet figure.

### P2

R-2R, same $R=10\,\mathrm{k}\Omega$, $V=10\,\mathrm{V}$, $R_F=12\,\mathrm{k}\Omega$. Output for code $0100$?

**Answer.** Weight $1/4$ of the MSB-half scale used above: $|v_o|=3\,\mathrm{V}$ (half of the 6 V MSB result), sign per the inverting summer.

Back to [[sem3/05-acd/notes/endsem-blocks/00-one-day|the order]].
