---
tags: [course/sns, endsem]
---

# Block 2 — Z-transform

About 18 marks on Nov 2022 (Q6–Q10). Nov 2025 Q4 (difference equation $\to H(z), h[n]$) and Q7 (final value). Same ROC logic as Laplace, on circles instead of vertical strips.

[[sem3/03-sns/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/03-sns/notes/endsem-blocks/01-laplace|Laplace]] · next [[sem3/03-sns/notes/endsem-blocks/03-sampling|sampling]].

## Summary

$$
X(z)=\sum_{n=-\infty}^{\infty}x[n]z^{-n}.
$$

ROC is an annulus. Causal: outside outermost pole (includes $\infty$). Stable: unit circle inside ROC. Causal and stable: every pole strictly inside $|z|=1$. The algebra $1/(1-az^{-1})$ is shared by $a^n u[n]$ and $-a^n u[-n-1]$; the ROC picks which.

![[sem3/03-sns/notes/endsem-blocks/figures/z-roc.svg]]

## Formulas

$$
a^n u[n]\leftrightarrow\frac{1}{1-az^{-1}}\ (|z|>|a|),\qquad
-a^n u[-n-1]\leftrightarrow\frac{1}{1-az^{-1}}\ (|z|<|a|)
$$

Final value (when legal):

$$
\lim_{n\to\infty}x[n]=\lim_{z\to 1}(1-z^{-1})X(z)
$$

- Legal iff every pole of $(1-z^{-1})X(z)$ is **strictly inside** the unit circle.

Initial value (causal): $x[0]=\lim_{z\to\infty}X(z)$.

Power series: match coefficients of $z^{-n}$ in a Taylor expansion (Nov 2022 $e^z$).

## Solved PYQs

### Nov 2022 Q9 — causal vs DTFT exists (6 marks)

$$
H(z)=\frac{1/3}{(1-z^{-1})(1-\tfrac12 z^{-1})}=\frac{2/3}{1-z^{-1}}-\frac{1/3}{1-\tfrac12 z^{-1}}.
$$

Poles at $z=1$ and $z=1/2$.

**Causal:** $|z|>1$:

$$
h[n]=\Bigl[\tfrac23-\tfrac13\bigl(\tfrac12\bigr)^n\Bigr]u[n].
$$

**DTFT exists (stable):** needs $|z|=1$ in ROC, but there is a pole **on** $|z|=1$. Strict BIBO stability fails (step component). Generalised FT needs a $\delta(\omega)$ term.

### Nov 2022 Q7 — $X(z)=e^z$ (4 marks)

$$
e^z=\sum_{k=0}^{\infty}\frac{z^k}{k!}.
$$

$z^k=z^{-(-k)}$ $\Rightarrow$ $n=-k\le 0$:

$$
x[n]=\frac{1}{(-n)!}\,u[-n].
$$

Left-sided. ROC: entire plane except possibly $\infty$.

### Nov 2022 Q6 — final-value trap (5 marks)

$x[n]=1$ for $n$ even $\ge 0$, else $0$. Limit as $n\to\infty$ **does not exist** (oscillates 1,0,1,0,…).

$$
X(z)=\frac{1}{1-z^{-2}}=\frac{z^2}{z^2-1}.
$$

Blind FVT: $(1-z^{-1})X(z)=z/(z+1)\to 1/2$ as $z\to 1$. Invalid: pole of $(1-z^{-1})X$ at $z=-1$ lies **on** the unit circle. $1/2$ is only the average.

### Nov 2022 Q10 — finite rect (3 marks)

$x[n]=u[n]-u[n-10]$ (ones on $0..9$).

$$
X(z)=\frac{1-z^{-10}}{1-z^{-1}}=\frac{z^{10}-1}{z^9(z-1)}.
$$

Zero at $z=1$ cancels the pole. ROC: $|z|>0$.

### Nov 2025 Q7 — FVT pairs

**(i)** $X_1(z)=(1+z^{-1})/(1-0.25 z^{-2})$. Check poles of $(1-z^{-1})X_1$; if inside unit circle, $\lim_{z\to 1}(1-z^{-1})X_1$.

**(ii)** $X_2(z)=1/(1+2z^{-1}-3z^{-2})$. Poles of $X_2$ or of $(1-z^{-1})X_2$ often sit on/outside $|z|=1$ — verify before quoting a number; if illegal, say the limit does not exist / theorem N/A.

### Nov 2025 Q4 — difference equation

$y[n]-\tfrac34 y[n-1]+\tfrac18 y[n-2]=x[n]$.

$$
H(z)=\frac{1}{1-\tfrac34 z^{-1}+\tfrac18 z^{-2}}=\frac{1}{(1-\tfrac12 z^{-1})(1-\tfrac14 z^{-1})}.
$$

Causal ROC $|z|>1/2$. Partial fractions $\to$ $h[n]=(A(\tfrac12)^n+B(\tfrac14)^n)u[n]$.

## Practice

### P1

$H(z)=1/(1-\tfrac12 z^{-1})$. Causal $h[n]$? Stable?

**Answer.** $h[n]=(\tfrac12)^n u[n]$, ROC $|z|>1/2$. Unit circle inside $\Rightarrow$ yes stable and causal.

### P2

Same algebra, ROC $|z|<1/2$. What is $h[n]$?

**Answer.** $h[n]=-(\tfrac12)^n u[-n-1]$.

Next: [[sem3/03-sns/notes/endsem-blocks/03-sampling|sampling]].
