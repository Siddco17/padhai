---
tags: [course/emft, endsem]
---

# Block 5 — Boundary conditions

About 12 marks, and they are short. May 2023 Q6 is 5 marks. May 2026 Q4B and Q4C are 2.5 each. Summer 2024 Q1(iv) is 2 marks and does not give an incoming angle. Normal-incidence reflection was 2 marks in 2024 and is off the 10 Nov list; it is the last section, ten minutes, and you skip it if block 1 is unfinished.

[[sem3/04-emft/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/04-emft/notes/endsem-blocks/04-faraday-displacement|Faraday]] · next [[sem3/04-emft/notes/endsem-blocks/06-vector-calculus|vector calculus]].

## Summary

At a flat interface the integral form of Maxwell becomes four continuity rules. The normal is the coordinate that is constant on the plane. On these papers that plane is $z=0$, so the normal is $z$ and the tangential pieces are $x$ and $y$. Evaluate a field that still contains $z$ on the plane $z=0$ before you apply the rule.

## Formulas

No free surface charge, no free surface current.

$$
E_{1t}=E_{2t},\qquad D_{1n}=D_{2n}
$$

$$
H_{1t}=H_{2t},\qquad B_{1n}=B_{2n}
$$

- $t$ is the part parallel to the interface. $n$ is the part along the normal.
- In a linear dielectric $\mathbf{D}=\varepsilon\mathbf{E}$ and $\mathbf{B}=\mu\mathbf{H}$. If only $\varepsilon_r$ is printed, take $\mu=\mu_0$ on both sides.
- Normal $D$ continuous means normal $E$ jumps when $\varepsilon$ jumps: $\varepsilon_1 E_{1n}=\varepsilon_2 E_{2n}$.
- Normal $B$ continuous. With the same $\mu$ on both sides, normal $H$ is continuous too.

Angle with the interface. If $\alpha$ is the angle between $\mathbf{E}$ and the plane,

$$
\sin\alpha=\frac{|E_n|}{|\mathbf{E}|}
$$

The angle with the normal is the complement. Say which one you computed. The question “with the interface” wants $\alpha$.

With no free surface charge, and $\theta$ measured from the normal,

$$
\frac{\tan\theta_1}{\tan\theta_2}=\frac{\varepsilon_1}{\varepsilon_2}
$$

Normal incidence from medium 1 onto medium 2. Off the 10 Nov list, kept because Summer 2024 Q1(vi) asked it.

$$
\eta=\eta_0\sqrt{\frac{\mu_r}{\varepsilon_r}},\qquad
\Gamma=\frac{\eta_2-\eta_1}{\eta_2+\eta_1}
$$

- $\Gamma$ multiplies the incident $\mathbf{E}$ to give the reflected $\mathbf{E}$.
- Air has $\eta_1=\eta_0$.

## Solved PYQs

### May 2023 Q6 — two dielectrics, $z=0$ (5 marks)

$z>0$: $\varepsilon_{r1}=4$. $z<0$: $\varepsilon_{r2}=3$. For $z\ge 0$,

$$
\mathbf{E}_1=5\mathbf{a}_x-2\mathbf{a}_y+3\mathbf{a}_z\quad\mathrm{kV/m}.
$$

No free surface charge is mentioned.

Tangential $\mathbf{E}$ is continuous, so the $x$ and $y$ components on the lower side stay $5$ and $-2$. Normal $D$:

$$
\varepsilon_0\cdot 4\cdot 3=\varepsilon_0\cdot 3\cdot E_{z2},\qquad E_{z2}=4.
$$

$$
\mathbf{E}_2=5\mathbf{a}_x-2\mathbf{a}_y+4\mathbf{a}_z\quad\mathrm{kV/m}.
$$

Angle with the interface:

$$
|\mathbf{E}_1|=\sqrt{38},\qquad\sin\alpha_1=\frac{3}{\sqrt{38}},\qquad\alpha_1=29.1^\circ,
$$

$$
|\mathbf{E}_2|=\sqrt{45},\qquad\sin\alpha_2=\frac{4}{\sqrt{45}},\qquad\alpha_2=36.6^\circ.
$$

The angles with the normal are $60.9^\circ$ and $53.4^\circ$. The question asks for the interface, so report $29.1^\circ$ and $36.6^\circ$.

### May 2026 Q4B — $\mathbf{E}_2$ and $\mathbf{D}_2$ (2.5 marks)

$z=0$ separates $\varepsilon_{r1}=2$ and $\varepsilon_{r2}=3$.

$$
\mathbf{E}_1=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+(5+z)\,\mathbf{a}_z.
$$

The boundary conditions fix the field on the plane. At $z=0$,

$$
\mathbf{E}_1=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+5\mathbf{a}_z.
$$

Tangential pieces pass through unchanged. Normal $D$:

$$
2\varepsilon_0\cdot 5=3\varepsilon_0 E_{z2},\qquad E_{z2}=\frac{10}{3}.
$$

$$
\mathbf{E}_2=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+\frac{10}{3}\mathbf{a}_z,
$$

$$
\mathbf{D}_2=6\varepsilon_0 y\,\mathbf{a}_x-9\varepsilon_0 x\,\mathbf{a}_y+10\varepsilon_0\,\mathbf{a}_z,
$$

both on $z=0$. The normal piece of $\mathbf{D}_2$ equals the normal piece of $\mathbf{D}_1$, which is $10\varepsilon_0$.

### May 2026 Q4C — $\mathbf{H}_2$ and $\mathbf{B}_2$ (2.5 marks)

Same interface, and the printed constants are still $\varepsilon_{r1}=2$, $\varepsilon_{r2}=3$. No $\mu_r$ is given, so $\mu=\mu_0$ on both sides.

$$
\mathbf{H}_1=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+(5+z)\,\mathbf{a}_z.
$$

Tangential $\mathbf{H}$ is continuous. Normal $\mathbf{B}$ is continuous, and with one value of $\mu$ the normal $\mathbf{H}$ is continuous as well. At $z=0$,

$$
\mathbf{H}_2=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+5\mathbf{a}_z,
\qquad
\mathbf{B}_2=\mu_0\mathbf{H}_2.
$$

The contrast with Q4B is the whole mark: $\varepsilon$ changes, so $E_z$ jumps; $\mu$ does not, so $H_z$ stays.

### Summer 2024 Q1(iv) — angle, missing the incoming direction (2 marks)

$\varepsilon_{r1}=9$, $\varepsilon_{r2}=8$. The paper does not give the angle on the incoming side, so there is no single degree to report. What the data do fix is

$$
\frac{\tan\theta_1}{\tan\theta_2}=\frac{9}{8},
$$

with $\theta$ from the normal. Write that, and say the incoming angle was not printed. A complete version is practice P1.

### Summer 2024 Q1(vi) — normal reflection, off the 10 Nov list (2 marks)

Air onto a dielectric with $\mu_r=8$, $\varepsilon_r=2$, normal incidence.

$$
\eta_2=\eta_0\sqrt{\frac{8}{2}}=2\eta_0,
\qquad
\Gamma=\frac{2\eta_0-\eta_0}{2\eta_0+\eta_0}=\frac13.
$$

## Practice

### P1

$z=0$, region 1 has $\varepsilon_{r1}=2$ and $\mathbf{E}_1=4\mathbf{a}_x+3\mathbf{a}_z$ on the plane. Region 2 has $\varepsilon_{r2}=6$. No free surface charge. Find $\mathbf{E}_2$ and the angle each field makes with the interface.

**Answer.** $E_{x2}=4$. $2\varepsilon_0\cdot 3=6\varepsilon_0 E_{z2}$, so $E_{z2}=1$. $\mathbf{E}_2=4\mathbf{a}_x+\mathbf{a}_z$. $\alpha_1=\sin^{-1}(3/5)=36.9^\circ$. $\alpha_2=\sin^{-1}(1/\sqrt{17})=14.0^\circ$.

### P2

Air, normal incidence, onto $\varepsilon_r=4$, $\mu_r=1$. Find $\Gamma$. Skip this if you are behind; it is the off-list formula.

**Answer.** $\eta_2=\eta_0/2$, $\Gamma=(1/2-1)/(1/2+1)=-1/3$. The minus sign is a reversal of the reflected $\mathbf{E}$.
