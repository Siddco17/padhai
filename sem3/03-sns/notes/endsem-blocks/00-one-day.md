---
tags: [course/sns, endsem]
aliases: [SNS one day, SnS blocks, ECL211 blocks]
---

# SnS endsem — one-day numerical blocks

Sat 28 Nov, 2–5 pm, Slot G. The 10 Nov list runs the full course: energy/power through Laplace, Z, and sampling. These blocks are the numerical paper only: what the question is asking, the formulas with every symbol, the PYQs worked in full, then the same shape to practise.

Open in this order. Each file is one sitting.

| Order | Block | Endsem marks | Time |
|---|---|---|---|
| 1 | [[sem3/03-sns/notes/endsem-blocks/01-laplace\|Laplace: ROC, inverse, IVT/FVT]] | about 20 on Nov 2022 + Nov 2025 | 2.5 h |
| 2 | [[sem3/03-sns/notes/endsem-blocks/02-z-transform\|Z-transform]] | about 18 on Nov 2022 | 2 h |
| 3 | [[sem3/03-sns/notes/endsem-blocks/03-sampling\|Sampling and aliasing]] | about 14 across Nov 2022, 2020, Nov 2025 | 1.5 h |
| 4 | [[sem3/03-sns/notes/endsem-blocks/04-convolution-lti\|Convolution and LTI DEs]] | about 12 on endsems; dominates every mid | 2 h |
| 5 | [[sem3/03-sns/notes/endsem-blocks/05-fourier\|Fourier: FS, FT, DTFT]] | about 12 | 1.5 h |
| 6 | [[sem3/03-sns/notes/endsem-blocks/06-signals-and-properties\|Signals and system properties]] | about 10 standing alone; every mid opener | 1 h |

![[sem3/03-sns/notes/endsem-blocks/figures/weightage.svg]]

The count is three ECL211-style papers: Nov 2022 endsem (50), Nov 2025 endsem (photo), and pieces of 2020–21, plus W24/2023 mids for convolution and signals. Nov 2025 leans hard on Laplace ROC strips and Z final-value traps — that is why blocks 1 and 2 sit first even though mids never reach them.

## If the day is only six hours

1. Laplace: one $H(s)$ causal vs stable, one four-ROC inverse, IVT/FVT on $10(2s+3)/[s(s^2+2s+5)]$.
2. Z: causal vs DTFT-exists inverse, $e^z$, final-value trap on the even-sample sequence, finite rect $u[n]-u[n-10]$.
3. Sampling: $\sin$ vs $\cos^2$ Nyquist, one sinc-product rate, one alias foldback.
4. One discrete geometric convolution, one RC step/impulse.
5. One CTFS by Euler, one CTFT pair.

Leave Direct Form II drawing polish and the multirate spectrum sketch if time is gone.

## Constants and habits, in the margin

$$
\sum_{k=0}^{n}a^k=\frac{1-a^{n+1}}{1-a}\ (a\neq 1),\qquad
\sum_{k=0}^{\infty}a^k=\frac{1}{1-a}\ (|a|<1)
$$

$$
e^{j\theta}=\cos\theta+j\sin\theta
$$

- Causal LTI $\Rightarrow$ $h$ right-sided $\Rightarrow$ Laplace ROC right of rightmost pole; Z ROC outside outermost pole.
- Stable LTI $\Rightarrow$ $j\Omega$-axis (Laplace) or unit circle (Z) inside the ROC.
- Same algebra $1/(1-az^{-1})$: $a^n u[n]$ has $|z|>|a|$; $-a^n u[-n-1]$ has $|z|<|a|$.
- $\mathrm{sinc}(at)=\sin(\pi a t)/(\pi a t)$ on these papers $\Rightarrow$ $f_m=a/2$, Nyquist rate $a$.

## Papers these blocks use

- Nov 2022 endsem, 50 marks: `resources/pyqs/SNS_PYQs.pdf` (third paper) and [[sem3/03-sns/problems/INDEX|problem sheets]]
- Nov 2025 endsem: `resources/pyqs/ECL211_End_Nov2025.jpg`
- Nov 2023 endsem: `resources/pyqs/ECL211_End_Nov2023.pdf`
- Dec 2024 EE (EEL202, 55 marks): `resources/pyqs/PYQ_W24_End_SNS_EEL202.pdf` — skip Q6 state-transition if not taught
- Mids / sessionals: same SNS_PYQs PDF; W24 mid solutions in `resources/pyqs/SNS_midsem_W24_solutions_new.pdf`

Longer reference: [[sem3/03-sns/notes/summary-sheet|summary sheet]] and the nine [[sem3/03-sns/problems/INDEX|problem modules]].
