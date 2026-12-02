---
tags: [course/acd, endsem]
---

# Block 2 — Diff pair and current mirror

About 18 marks on the endsems, and the heaviest slice of the March 2022 mid. April 2021 opens with $I_{C4}$ and an unbalanced differential amplifier. May 2026 Q1b is a constant-current differential pair with collector voltages.

[[sem3/05-acd/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/05-acd/notes/endsem-blocks/01-opamp-linear-and-params|linear]] · next [[sem3/05-acd/notes/endsem-blocks/03-schmitt-nonlinear|Schmitt]].

## Summary

Two matched transistors share one tail current. At rest the tail splits in half. A difference at the bases steals current from one side to the other; a common move hardly changes the split if the tail is stiff. A current mirror builds that stiff tail: one diode-connected transistor sets $I_{\mathrm{ref}}$, a matched copy delivers the same current.

![[sem3/05-acd/notes/endsem-blocks/figures/diff-pair.svg]]

![[sem3/05-acd/notes/endsem-blocks/figures/current-mirror.svg]]

## Formulas

Tail current, resistor to $-V_{EE}$, bases near ground:

$$
I_T=\frac{|V_{EE}|-0.7}{R_E},\qquad I_{E1}=I_{E2}=\frac{I_T}{2}
$$

- $R_E$ is the emitter (tail) resistor. $|V_{EE}|$ is the magnitude of the negative rail.
- $V_{BE}=0.7\,\mathrm{V}$ unless the paper prints another number.
- With $\beta$ large, $I_C\approx I_E$.

Emitter small-signal resistance:

$$
r_e=\frac{V_T}{I_E},\qquad V_T\approx 26\,\mathrm{mV}
$$

Single-ended differential gain (one collector to ground):

$$
A_d\approx\frac{R_C}{2r_e}
$$

Balanced (collector-to-collector): about twice that, $R_C/r_e$.

Current mirror. Diode-connected reference:

$$
I_{\mathrm{ref}}=\frac{V_{CC}-0.7}{R},\qquad I_C\approx I_{\mathrm{ref}}
$$

- Matched transistors, same $V_{BE}$, copy the current. An emitter resistor on the output transistor (Widlar) reduces the copy; April 2021 Q1a is that picture — read the figure before writing $I_{C4}=I_{\mathrm{ref}}$.

Collector quiescent voltage:

$$
V_C=V_{CC}-I_C R_C
$$

## Solved PYQs

### Crash / Assignment style — tail split

$V_{EE}=-10\,\mathrm{V}$, $R_E=2\,\mathrm{k}\Omega$, matched pair.

$$
I_T=\frac{10-0.7}{2\,\mathrm{k}}=4.65\,\mathrm{mA},\qquad I_E=2.325\,\mathrm{mA}.
$$

With $R_C=3\,\mathrm{k}\Omega$, $V_{CC}=20\,\mathrm{V}$: $V_C=20-2.325\times 3=13.025\,\mathrm{V}$.

### May 2026 Q1b — CCS differential pair

$10\,\mathrm{mA}$ constant-current source, $V_{CC}=12\,\mathrm{V}$, $R_C=1\,\mathrm{k}\Omega$ each side, inputs at $100\,\mathrm{mV}$ (read fig. for whether that is common or differential).

At rest (equal bases): each collector gets $5\,\mathrm{mA}$,

$$
V_C=12-5\,\mathrm{mA}\times 1\,\mathrm{k}\Omega=7\,\mathrm{V}
$$

w.r.t. ground on each collector. If the inputs are a small differential around the same common value, the collectors move opposite ways by roughly $g_m R_C$ times half the differential; the quiescent number above is what they want first.

### March 2022 mid Q1 — mirror + differential gain (4 marks)

Typical set A: $R_B=8\,\mathrm{k}\Omega$, $R=10\,\mathrm{k}\Omega$, $R_C=10\,\mathrm{k}\Omega$, $V_{CC}=15\,\mathrm{V}$, $V_{EE}=-10\,\mathrm{V}$. Diode (reference) current from the figure’s bias path; differential gain $R_C/r_e$ or $R_C/(2r_e)$ depending on balanced vs single-ended — read which output the figure marks. Procedure:

1. Find $I_{\mathrm{ref}}$ from the diode-connected side (KVL with $0.7\,\mathrm{V}$).
2. Tail $=I_{\mathrm{ref}}$ (mirror copy). Each $I_E=I_T/2$.
3. $r_e=26\,\mathrm{mV}/I_E$.
4. Gain from the formula that matches single-ended or balanced.

### April 2021 Q1d — unbalanced differential amp (2 marks)

Printed: $R_{C1}=R_{C2}=10\,\mathrm{k}\Omega$, $V_{\mathrm{in}1}=1.3\,\mathrm{V}$, $V_{\mathrm{in}2}=0.5\,\mathrm{V}$, $R_{s1}=R_{s2}=2.7\,\mathrm{k}\Omega$, $R_E=5.6\,\mathrm{k}\Omega$, $\beta=5$, $V_{CC}=+12\,\mathrm{V}$, $V_{EE}=-12\,\mathrm{V}$, $R_{id}=12\,\mathrm{k}\Omega$.

Draw dual-input unbalanced-output: output from one collector only.

$$
I_E\approx\frac{|V_{EE}|-V_{BE}}{2R_E}
$$

is the first shot when bases are near ground through the source resistors; with $\beta=5$ you must iterate base currents. Differential input $v_d=1.3-0.5=0.8\,\mathrm{V}$. Voltage gain single-ended $\approx R_C/(R_E'+r_e)$ with the large signal on one side — this question is mostly DC operating point then $A_d=v_o/v_d$. Use the printed $R_{id}=12\,\mathrm{k}\Omega$ if they ask for input resistance rather than deriving $\beta(2r_e)$.

## Practice

### P1

Matched pair, $R_E=10\,\mathrm{k}\Omega$ to $-8\,\mathrm{V}$. Find $I_T$ and each $I_E$.

**Answer.** $I_T=(8-0.7)/10\,\mathrm{k}=0.73\,\mathrm{mA}$. Each $I_E=365\,\mu\mathrm{A}$.

### P2

$I_E=1\,\mathrm{mA}$, $R_C=2\,\mathrm{k}\Omega$. Approximate single-ended $A_d$.

**Answer.** $r_e=26\,\Omega$. $A_d\approx R_C/(2r_e)=2000/52\approx 38.5$.

Next: [[sem3/05-acd/notes/endsem-blocks/03-schmitt-nonlinear|Schmitt and nonlinear]].
