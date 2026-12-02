# Endsem catch-up — restart Mon 16 Nov

**Vault:** [[Home]] · dates and PYQ files: [[sem3/_meta/endsem-syllabus|endsem syllabus]] · who you are on paper: [[sem3/_meta/academic-background|academic background]]

Fri 13–Sun 15 did not happen. This replaces the “start Fri 13” calendar. Pass menus below are unchanged; only the **method** and the **days** moved.

**Target:** ≥50% on every theory paper. On a 50-mark paper that is **26 or better**. Not SGPA 7.2 this fortnight. With MNI at 4/30, ACD at 9/30, and EMFT internals already 20/50 (mid 8 + quiz 12), half the endsem is what keeps those three on the pass side. DCHD (mid 18/30) and FoML (mid 18/30) can finish higher if the blocks are done. LA and SnS mids are still unrecorded — treat them like the others.

**FoML is locked: Fri 20 Nov, 2–5 pm (Slot A).**

You are a **visual learner**. Cold summaries in `notes/summary-sheet.md` (linked from [[Home]]) are still fine if a paragraph is opaque — then stop reading and draw. Coach runs **one block at a time** in chat: reply `starting`, then `done` (or a photo of the visual card).

---

## How a block works (90 minutes) — visual-first

Phone in another room (charges across the room). One subject. One procedure. App-lock Reels/YouTube for the window.

1. **15 min — Picture.** Open only the named section. Draw the circuit / axes / table / arrow diagram / K-map / phasor / Maxwell box **before** copying formulas. One page max. If there is nothing to draw, sketch the procedure as 4–6 boxes with arrows.
2. **10 min — Formula on the picture.** Write the boxed formula **on** the sketch. Say the sentence once out loud.
3. **50 min — One PYQ of that type.** Notes open for the first attempt. When stuck: redraw the picture from memory, then open only that patch. If a step needs KVL or a definition, open only that patch, then return.
4. **15 min — Visual card.** Three lines (“If I see ___, I write ___”) **plus a tiny redraw** of the same picture. That card is the only thing you reread the morning of the paper.

Stuck for more than 20 minutes: open the worked solution, copy the pattern once by hand (including the sketch), close it, and do a second question of the same type without looking. Do not open a new chapter to get unstuck.

**Visual defaults by subject**

| Subject | Draw first |
|---|---|
| LA | matrix → row picture → arrows for free variables; eigen: 2D “stretch” axes |
| MNI | bridge schematic + phasor; ramp error as a lag triangle; loading as parallel resistors |
| EMFT | Gauss pillbox / cylinder / sphere; Maxwell as four labeled boxes; skin depth as decaying wave |
| ACD | op-amp stick figure with gains; Schmitt hysteresis loop; Wien RC diamond |
| SnS | time-shift sketches with labeled corners; ROC as shaded half-plane / outside circle; convolution flip-slide |
| DCHD | K-map blobs; excitation table; Mealy bubbles for `1101` |
| FoML | Bayes as two-branch tree; confusion matrix grid; one tree-split diagram |

**Three blocks a day.** Aim 10:00, 14:00, 20:00 (shift if a class/lab ate the morning). Done by 21:30. Bed by **00:30** (exam nights earlier). An all-nighter before a 2 pm paper spends the next paper.

If you only finish two blocks, the day still counts as long as **block A** happened. Do not add a fourth subject to “catch up”.

If a class or lab is still on through Tue 17, go. Do block A when you get back and drop block C.

Friends after **21:30** only if A and B are done. `iem-fr-eq`, the dashboard, and JyotAI stay closed until 1 Dec.

If frozen: 10-minute timer, draw **only** the picture for block A, then message `starting`.

**Thu 19:** **LA quiz 11:00 am** and **DCHD quiz 2–3 pm** (section plan; Satpute OK still soft). Morning = LA drill; early afternoon = DCHD sheet; late afternoon/evening = FoML as written below.

---

## Why the days are in this order

| Paper | When | Day-before buffer |
|---|---|---|
| **FoML** | **Fri 20, 2–5** | Thu 19 afternoon |
| LA | Mon 23, 2–5 | Sun 22, full day |
| MNI | Wed 25, 2–5 | Tue 24, holiday |
| EMFT | Thu 26, 2–5 | Wed night after MNI |
| ACD | Fri 27, 2–5 | Thu night |
| SnS | Sat 28, 2–5 | Fri night |
| DCHD | Mon 30, 2–5 | Sun 29 |

Missed Fri–Sun work is compressed into **Mon 16–Wed 18** (still three blocks/day, no fourth subject). EMFT / ACD / SnS still need to be writable before Mon 23; exam-week nights are sheet-only. MNI definitions start Mon 16 so Tue 24 is practice. DCHD conversion thumbnail sits on Wed 18; sequential waits for Sun 29.

---

## What “half the paper” is, per course

Do these until you can write them with the sheet face-down (and redraw the picture). Leave the rest closed even if the syllabus lists it.

### LA — Mon 23

Crash course stops at rank. Blocks 0–3 are the basics. The endsem list adds eigen, least squares, PSD, SVD, and one gradient step. No endsem PYQ is filed. Use the September paper only as a reminder of how they ask elimination; the new marks are the procedures below.

1. Gaussian elimination and back-substitution, including a zero pivot (`crash-course.md` Block 1, the 3×3 and PS2 #5).
2. Complete solution \(x = x_p + x_n\), free variables, “no solution” when a row is \(0 = 1\) (Block 2).
3. Rank, basis of the column space, basis of the nullspace, injective/surjective from \(r\) (Block 3).
4. \(2\times 2\) eigenvalues. For \([[a,b],[c,d]]\), solve \(\lambda^2 - (a+d)\lambda + (ad-bc) = 0\). Eigenvector from \((A-\lambda I)v = 0\).
5. Symmetric and every \(\lambda \ge 0\) means PSD. Symmetric and every \(\lambda > 0\) means PD. Write that sentence.
6. Least squares: solve \(A^\mathsf{T} A \hat{x} = A^\mathsf{T} b\) on a 2-point fit. One gradient step \(\theta := \theta - \alpha \nabla L\).
7. SVD as shapes only: \(A = U\Sigma V^\mathsf{T}\), \(\Sigma\) diagonal and nonnegative, columns of \(U\) and \(V\) orthonormal. PCA: center the data, the first right singular vector is the direction of largest variance.

Leave closed: KKT, Newton, a 4-vector Gram–Schmidt, a full SVD computation unless the matrix is \(2\times 2\) and you still have time.

### MNI — Wed 25

Mid was 4/30. The only real endsem script is `sem3/06-mni/resources/pyqs/MI_PYQs.pdf` (ECL204 re-exam, Dec 2022). The two files named `PYQ_W23_End_MNI_EEL201.pdf` and `PYQ_W24_End_MNI_EEL201.pdf` are Network Theory. Do not open them.

1. Accuracy, precision, resolution, sensitivity, hysteresis, in one line each (crash Block 0).
2. Limiting error for a sum, a product, a quotient, and a power (Block 1, section 1.4). This is the algebra that scores.
3. First-order lag on a ramp: error \(= \tau \times\) rate. The Dec 2022 thermometer is \(\tau = 0.75\) min on a \(1^\circ\)C/min ramp (Block 2).
4. One bridge written fully, with the phasor sketch: Schering. Wheatstone quarter / half / full as the same balance idea, not four new derivations (Block 3).
5. Voltmeter loading: the meter resistance sits in parallel with the thing it measures.
6. One transducer plugged into a formula: the thermistor deflection bridge **or** the capacitive level transducer from that same PDF. Charge amplifier, if it shows up: \(v_o = -q/C_f\).
7. Meter extension, once: shunt \(R_{sh} = R_m/(m-1)\), multiplier \(R_{se} = R_m(m-1)\).

Leave closed: IEEE-488, the energy-meter essay, Q-meter, pyrometer theory, quadratic-regression derivation. A “draw and label” diagram is a 15-minute copy from the 3 Nov notes on Tue 24 night, not a chapter.

### EMFT — Thu 26

Physics was an FF, then about a 5. The crash course is electrostatics. The 10 Nov syllabus goes through a wave in a conducting medium and stops before reflection and SWR, so those stay closed. Five blocks will not make this feel known. They will make three procedures writable, and those three are the half.

1. Vector, magnitude, unit vector, dot, cross (crash Block 0). One projection.
2. Gauss, three cases only. Point charge \(E = Q/(4\pi\varepsilon r^2)\). Infinite line \(E = \lambda/(2\pi\varepsilon\rho)\). Sphere: outside like a point charge at the centre, inside a uniform sphere \(E = \rho_v r/(3\varepsilon)\).
3. The four Maxwell equations, copied until you can write them cold:

\[\nabla\cdot\mathbf{D}=\rho_v,\quad \nabla\cdot\mathbf{B}=0,\quad \nabla\times\mathbf{E}=-\partial\mathbf{B}/\partial t,\quad \nabla\times\mathbf{H}=\mathbf{J}+\partial\mathbf{D}/\partial t\]

4. One conducting-medium numerical from `sem3/04-emft/resources/pyqs/EMFT_PYQs.pdf`, the May 2023 pages (distilled water / freshwater, or the Poynting question). Copy \(\eta\), \(\alpha\), and skin depth off that solution the first time, then redo the arithmetic with the sheet closed. Good-conductor skin depth to memorise: \(\delta = \sqrt{2/(\omega\mu\sigma)}\).

Leave closed: magnetic vector potential, a Stokes proof, reflection coefficient, SWR, Brewster.

### ACD — Fri 27

Mid was 9/30 because KVL and the ideal op-amp were missing. The crash course is the linear half and tells you to skip Schmitt, filters, and 555. The endsem will ask those. Learn the linear gains from the crash course, then the four formulas below, then the April 2021 paper (`sem3/05-acd/resources/pyqs/Endsem_2021.pdf`) for slew, bandwidth, and the oscillator.

1. Inverting \(v_o = -(R_f/R_{in})v_{in}\). Non-inverting \(v_o = (1+R_f/R_1)v_{in}\). Virtual short: \(v_+ = v_-\) while the loop is negative and the output is not stuck at a rail. Summing amplifier is the same node equation.
2. Slew rate \(= \Delta v_o / \Delta t\). Time to swing a given voltage, and the largest frequency of a sine before the output distorts.
3. Gain–bandwidth: closed-loop bandwidth \(\approx\) GBW / closed-loop gain. The April 2021 non-inverting gain of 50 is this question.
4. Schmitt thresholds from the divider on the feedback. In the form already in your notes, \(V_{UT} = \beta V_{sat}\), \(V_{LT} = -\beta V_{sat}\), \(\beta = R_1/(R_1+R_2)\), hysteresis \(= V_{UT}-V_{LT}\). Draw the circuit before you assign the letter \(R_1\).
5. Wien bridge: \(f = 1/(2\pi RC)\), and the gain that keeps it oscillating is at least 3.
6. 555 astable, as a plug-in only: \(f = 1.44/((R_A+2R_B)C)\).
7. Integrator: a resistor across the capacitor stops the output walking to the rail at DC. First-order low-pass cutoff \(1/(2\pi RC)\).

One diff-pair tail, because the mid died on it: \(I_T = (|V_{EE}|-0.7)/R_E\), then split in half for a matched pair (crash Block 0.1). One numerical. Stop there.

Leave closed: Ebers–Moll current-mirror derivation, log and antilog, PLL capture range, the 723 regulator, multiple-feedback filter design.

### SnS — Sat 28

Math is the stronger side. The solved sheets are `sem3/03-sns/problems/`. Start at the index. The crash course covers signals through Fourier series. Laplace, Z, and sampling live in modules 07, 08, and 09.

1. Energy vs power: a pulse is energy, a step is power, a ramp is neither (crash Block 0).
2. Sketch \(x(at-b)\) by writing \(a(t-b/a)\) first. Label every corner (Block 1).
3. One system, four answers: linear, time-invariant, causal, stable, each with one line (Block 2).
4. One convolution. Discrete, with the geometric sum \(\sum_{k=0}^{n} a^k = (1-a^{n+1})/(1-a)\) (module 03).
5. Sampling: Nyquist rate \(= 2f_{max}\). Say what aliases if you sample slower. The W24 paper’s 5 kHz signal is the question (`PYQ_W24_End_SNS_EEL202.pdf`).
6. Laplace ROC. Causal means right-sided, ROC to the right of the rightmost pole. Stable means the \(j\omega\) axis is inside the ROC. If a pole is in the right half-plane, a causal system cannot be stable. Do the 2022 question \(H(s) = (s+5)/((s+2)(s+3))\) from module 08.
7. Z, same story. Causal means ROC outside the outermost pole. Stable means the unit circle is inside the ROC. One question from module 09.

Leave closed: proving every Fourier property, the uncertainty-principle proof, and W24 Q6 (state-transition matrix — that is a networks/control question).

### DCHD — Mon 30

Mid 18/30. Sunday 29 is a real day, which is why this paper can go past half. Crash blocks 0, 2, and 4 are the combinational marks. Sequential is Sunday, from the excitation table, not from a Verilog tutorial.

1. Base conversion, hex via 4 bits, octal via 3 bits, and one 2’s-complement subtraction (crash Block 0).
2. One 4-variable K-map, SOP, with don’t-cares (Block 2).
3. One function built with a MUX (Block 4).
4. JK and D excitation tables. One synchronous counter. Unused states go in as \(X\). After the equations, check one unused state and say whether it locks out.
5. One Mealy state diagram for `1101`, non-overlapping. The diagram is the marks. The gate circuit only if the diagram is already clean.

Leave closed: Quine–McCluskey on more than a short table, hazard essays, a VHDL testbench. If a 5-mark “write a module” appears, one `always @(posedge clk)` counter is enough, and only after the counter on paper works.

A quiz proposed for Mon 30, 6–7 pm, is the same sheet. Do not learn a new topic between the paper and the quiz.

### FoML — Fri 20 Nov, 2–5 (Slot A)

Best mid of the filed scores. Half the paper is a short list you have already seen once.

1. Bayes, MAP: compare likelihood × prior. The cancer-test numbers in crash Block 0. Redo them closed-book. **Draw the two-branch tree.**
2. One confusion matrix: precision, recall, F1 (Block 2). **Draw the 2×2 grid.**
3. One decision-tree split. Entropy or Gini, then information gain (Block 5). One split, not a whole tree. **Draw the split.**
4. One gradient step, or the normal equation on two points (Block 4). Same arithmetic as LA least squares.
5. Logistic: the sigmoid, and one sentence that the loss is cross-entropy.

Leave closed: backpropagation, k-means, a PCA proof. A short Naive Bayes table only if time remains after the five above.

---

## The days (from Mon 16)

Fri 13–Sun 15 are struck. Do not “finish” them as a backlog.

### Mon 16 Nov (after sleep — first real day)

- **A — LA.** `sem3/01-linear-algebra/notes/crash-course.md` Block 0–1: draw the three columns, eliminate the lecture \(3\times 3\), back-substitute. Then one \(2\times 2\) eigen (characteristic equation on the sketch). Done when you can say “\(Ax=b\) means \(b\) is a combination of the columns” and produce the unknowns.
- **B — MNI.** Crash Block 0: four definitions as a tiny labeled strip. Block 1 §1.4 only (limiting errors). Sketch sum/product as error arrows. Do \(R = P/I^2\) with the solution covered.
- **C — EMFT.** Crash Block 0: one vector → magnitude, unit vector, one projection sketch. Then **one** Gauss case (sphere or line) from Block 2 — draw the surface before the formula.

### Tue 17 Nov

- **A — LA.** Crash Block 2–3. One infinite-solution and one \(0=1\) row. Draw free-variable arrows. Write \(x_p\), nullspace basis, rank, and the injective/surjective sentence from \(r\).
- **B — SnS.** Crash Block 0: pulse / step / ramp as three sketches. Block 1: one W24-style transform (\(x(3t)\), \(x(3t+2)\), or \(x(-2t-1)\)) with every corner labeled. Then sampling: “Nyquist \(= 2f_{max}\)” and the 5 kHz question in `PYQ_W24_End_SNS_EEL202.pdf`.
- **C — ACD.** Crash Block 2.1: draw inverting and non-inverting stick figures, write both gains on them. Section 2.6: one slew-rate number. Skip Schmitt today.

### Wed 18 Nov

- **A — LA.** Two-point least squares: solve \(A^\mathsf{T} A \hat{x} = A^\mathsf{T} b\) by hand (draw the residual stick). PSD/PD sentence for one symmetric \(2\times 2\). One gradient step with a made-up \(\alpha\). SVD shapes + PCA sentence only if time left (also covers FoML least squares — do not repeat on Thu).
- **B — EMFT.** Four Maxwell equations as four labeled boxes until blank-sheet. Then one May 2023 wave/Poynting question from `EMFT_PYQs.pdf`. First pass: copy \(\eta\), \(\delta\) off the solution onto a decaying-wave sketch. Second pass: arithmetic, sheet closed.
- **C — MNI + DCHD thumbnail.** Crash Block 3: Schering only, full phasor sketch, then the Schering question in `MI_PYQs.pdf`. Last 20 min: DCHD Crash Block 0 — one hex↔binary and one 2’s-complement subtraction as a bit picture. Sequential stays for Sun 29.

### Thu 19 Nov — LA quiz 11 am, DCHD quiz 2–3 pm, FoML eve

- **Morning — LA quiz drill, then paper at 11:00.** Crash Blocks 0–3 flash: elimination sketch, free-variable arrows, one \(2\times 2\) eigen, one 2-point least squares if time. Quiz first; do not open FoML before it.
- **Early afternoon — DCHD quiz, 2–3 pm.** Mano unused-states-as-\(X\), one K-map, JK/D excitation table, one short counter. Same sheet as Sun 29 thumbnail, compressed.
- **Late afternoon — FoML A.** Crash Block 0 cancer test closed-book (Bayes tree). Block 2: one precision/recall/F1 from a drawn \(2\times 2\).
- **Evening — FoML B + light ACD.** Crash Block 5: one information-gain split diagram. Optional Bishop SVM skim only if energy left (`resources/20261117T054709Z_eb38c07c_SVM_reference.jpg` → pg 226–331). Schmitt card + Wien card from the ACD menu (one number each). Bed by 00:00.

### Fri 20 Nov — FoML, 2–5

- **Morning only FoML.** Redo Bayes tree, confusion matrix, one tree split, one gradient step / normal equation, sigmoid sentence. Paper at 2.
- **Evening, 45 min:** LA one-page sheet **with sketches** (elim, nullspace arrows, one eigen stretch). Bed by 23:30.

### Sat 21 Nov

- **A — LA.** Timed 90 min, no notes: one elimination, one nullspace, one \(2\times 2\) eigen, one 2-point least squares if time.
- **B — ACD.** From memory: redraw inverting, non-inverting, Schmitt loop, integrator with \(R_f\). One number on each. Then April 2021 slew + gain-50 bandwidth if dirty.
- **C — SnS.** Module 08 causal-vs-stable \(H(s)=(s+5)/((s+2)(s+3))\) — shade the ROC first. Then module 09, one Z ROC (unit circle). Same words as Laplace.

### Sun 22 Nov — LA eve

- **A — LA, 2 hours.** The seven procedures in the menu, timed, no new topic. Write the one-page sheet from memory (sketches included). That page is Monday morning.
- **B — 45 min.** EMFT page from memory (Gauss cases, four Maxwell boxes, \(\delta\)).
- **C — 45 min.** ACD page from memory.

Bed by 23:00.

### Mon 23 Nov — LA, 2–5

Morning: read the one page. No new problem. After the paper, eat. Optional 40-minute MNI bridge reread. Bed.

### Tue 24 Nov — holiday, MNI day

- **A.** Definitions from memory. Two limiting-error combinations (product and power) with error-arrow sketches.
- **B.** `MI_PYQs.pdf`, stop after: loading, ramp thermometer, Schering, thermistor bridge, capacitive level. Redraw, don’t re-derive from a chapter.
- **C.** The dirty question, then shunt and multiplier once with a number.

Night, 30 min: EMFT page. Wednesday night will be tired.

### Wed 25 Nov — MNI, 2–5

Morning: MNI sheet only. Night: four Maxwell boxes and \(\delta\) once; reread the wave numerical already done. No new EMFT topic.

### Thu 26 Nov — EMFT, 2–5

Morning: EMFT sheet. Night, 60 min: ACD sheet, then April 2021 slew and Wien timed.

### Fri 27 Nov — ACD, 2–5

Morning: ACD sheet. Night: SnS card — energy vs power, Nyquist, causal ROC, stable ROC (tiny sketches) + one convolution from module 03. Bed.

### Sat 28 Nov — SnS, 2–5

Morning: that card plus six pairs you use (pulse, exponential decay, step, \(\delta(t)\), \(a^n u[n]\), delayed step). Evening off. DCHD starts Sunday morning.

### Sun 29 Nov — DCHD

- **A.** Crash Block 2. One 4-variable K-map with don’t-cares (blobs). If Wed 18 conversions feel gone, one subtraction first inside this block; shorten the K-map rather than adding an hour.
- **B.** JK and D excitation tables from empty. One synchronous counter. Unused states \(X\). Check one unused state for lockout.
- **C.** Mealy diagram for `1101`, non-overlapping. Gate circuit only after the bubbles are stable.

Night: excitation table and counter from memory.

### Mon 30 Nov — DCHD, 2–5

Morning: that sheet. If the quiz is the same evening, it is the same sheet.

---

## If a day collapses

Do block A and the visual card. The next morning’s block A does not move to “finish yesterday”. Missed must-haves steal the next block C, in this order:

1. LA elimination and nullspace, before Sun 22.
2. MNI limiting error and one bridge, before Tue 24 night.
3. EMFT Gauss and the four Maxwell equations, before Wed 25 night.
4. ACD inverting, non-inverting, slew, Wien, before Thu 26 night.
5. SnS ROC sentences and one convolution, before Fri 27 night.

Everything else on a bad day can wait.

---

## Gemini Pro prompts (visual)

Paste notes/PDF under the prompt.

**After a failed PYQ**

```text
I am VNIT ECE Sem 3, visual learner. Subject: {SUBJECT}. Target: pass (≥50%).
Here is the question and my attempt.
Reply with ONLY:
(1) one simple diagram or labeled sketch I should redraw from memory (ASCII/Mermaid ok),
(2) the 5–8 step procedure keyed to that diagram,
(3) where I went wrong in one line,
(4) one similar mini-problem with answer hidden until I ask.
No full chapter.
```

**Morning of a paper**

```text
Subject: {SUBJECT}. Visual learner. Here is my one-page sheet (text + sketch descriptions).
Turn it into a 10-item exam scan checklist. For each item, say “draw X first” or “compute Y”.
Flag definition-dump vs numerical.
```

**Quiz night before (19 Nov)**

```text
Quiz tomorrow on {SUBJECT}. Topics: {LIST}. Visual learner.
45-minute drill: 6 “draw this” prompts, then 2 numericals.
Reveal answers only when I say “answer”.
```
