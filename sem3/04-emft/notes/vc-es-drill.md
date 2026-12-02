# Vector calculus and electrostatics — formulas, worked Sadiku, practice

Cold-read companion to [[sem3/04-emft/notes/midsem-formulas|the memory sheet]]. Scope is the same as the 9 Sep 2026 mid and the teaching-plan blocks: vector calculus, then electrostatics. Every numbered example below is from Sadiku, *Elements of Electromagnetics* (the PDF in `resources/books/`). Practice answers are computed the same way and checked against the printed practice-exercise answers where Sadiku gives one. Each section ends with the matching questions from the 10 Mar 2022 mid (25 marks, Groups A–D), the 28 Feb 2023 mid (30 marks), and the 9 Sep 2026 mid (30 marks). May 2023 Q10 is the one vector question on that waves paper.

Cover the **Answer** line and do the practice before reading it.

Constants used on every numerical:

$$
\varepsilon_0=\frac{10^{-9}}{36\pi}\,\mathrm{F/m},\qquad
\frac{1}{4\pi\varepsilon_0}=9\times 10^9,\qquad
1\,\mathrm{nC}=10^{-9}\,\mathrm{C},\quad 1\,\mu\mathrm{C}=10^{-6}\,\mathrm{C}.
$$

Put units on the final line. A missing vector component is $0$.

---

## 1. Vector algebra

![[sem3/04-emft/notes/figures/vc-dot-cross.svg]]

$$
|\mathbf{A}|=\sqrt{A_x^2+A_y^2+A_z^2},\qquad
\hat{\mathbf{A}}=\mathbf{A}/|\mathbf{A}|,\qquad
\mathbf{A}=|\mathbf{A}|\,\hat{\mathbf{A}}.
$$

$$
\mathbf{A}\cdot\mathbf{B}=|\mathbf{A}||\mathbf{B}|\cos\theta=A_xB_x+A_yB_y+A_zB_z.
$$

Scalar projection of $\mathbf{A}$ on $\mathbf{B}$: $(\mathbf{A}\cdot\mathbf{B})/|\mathbf{B}|$. Vector projection: $[(\mathbf{A}\cdot\mathbf{B})/|\mathbf{B}|^2]\,\mathbf{B}$.

$$
\mathbf{A}\times\mathbf{B}=
\begin{vmatrix}
\mathbf{a}_x&\mathbf{a}_y&\mathbf{a}_z\\
A_x&A_y&A_z\\
B_x&B_y&B_z
\end{vmatrix}
,\qquad
|\mathbf{A}\times\mathbf{B}|=|\mathbf{A}||\mathbf{B}|\sin\theta.
$$

Volume of the parallelepiped: $|\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C})|$. Area of the parallelogram: $|\mathbf{A}\times\mathbf{B}|$.

Perpendicular $\Rightarrow$ dot $=0$. Parallel $\Rightarrow$ cross $=\mathbf{0}$.

### Worked — Sadiku Example 1.1

$\mathbf{A}=10\mathbf{a}_x-4\mathbf{a}_y+6\mathbf{a}_z$, $\mathbf{B}=2\mathbf{a}_x+\mathbf{a}_y$.

(a) Component of $\mathbf{A}$ along $\mathbf{a}_y$ is the scalar $A_y=-4$. The vector piece is $-4\mathbf{a}_y$.

(b) $3\mathbf{A}-\mathbf{B}=(30,-12,18)-(2,1,0)=(28,-13,18)$.

$$
|3\mathbf{A}-\mathbf{B}|=\sqrt{28^2+13^2+18^2}=\sqrt{1277}=35.74.
$$

(c) $\mathbf{C}=\mathbf{A}+2\mathbf{B}=(14,-2,6)$, $|\mathbf{C}|=\sqrt{236}$.

$$
\hat{\mathbf{C}}=\frac{14\mathbf{a}_x-2\mathbf{a}_y+6\mathbf{a}_z}{\sqrt{236}}=0.9113\mathbf{a}_x-0.1302\mathbf{a}_y+0.3906\mathbf{a}_z.
$$

### Worked — Sadiku Example 1.4

$\mathbf{A}=3\mathbf{a}_x+4\mathbf{a}_y+\mathbf{a}_z$, $\mathbf{B}=2\mathbf{a}_y-5\mathbf{a}_z$. Angle between them.

$$
\mathbf{A}\cdot\mathbf{B}=8-5=3,\quad |\mathbf{A}|=\sqrt{26},\quad |\mathbf{B}|=\sqrt{29},
$$

$$
\cos\theta=\frac{3}{\sqrt{26\cdot 29}}=0.1092,\qquad \theta=83.73^\circ.
$$

Same angle from the cross product: $\mathbf{A}\times\mathbf{B}=-22\mathbf{a}_x+15\mathbf{a}_y+6\mathbf{a}_z$, $|\mathbf{A}\times\mathbf{B}|=\sqrt{745}$, $\sin\theta=0.994$.

Scalar projection of $\mathbf{A}$ on $\mathbf{B}$ is $3/\sqrt{29}$. Vector projection is $(3/29)\mathbf{B}$.

### Practice

1. Sadiku Practice 1.1. $\mathbf{A}=\mathbf{a}_x+3\mathbf{a}_z$, $\mathbf{B}=5\mathbf{a}_x+2\mathbf{a}_y-6\mathbf{a}_z$. Find $|\mathbf{A}+\mathbf{B}|$, $5\mathbf{A}-\mathbf{B}$, the component of $\mathbf{A}$ along $\mathbf{a}_y$, and a unit vector parallel to $3\mathbf{A}+\mathbf{B}$.

**Answer:** $7$; $(0,-2,21)$; $0$; $\pm(0.9117\mathbf{a}_x+0.2279\mathbf{a}_y+0.3419\mathbf{a}_z)$.

2. Sadiku Practice 1.4. Same $\mathbf{A}$ and $\mathbf{B}$. Find the angle between them.

**Answer:** $120.6^\circ$. ($\mathbf{A}\cdot\mathbf{B}=-13$, $|\mathbf{A}|=\sqrt{10}$, $|\mathbf{B}|=\sqrt{65}$.)

3. Sadiku Practice 1.6. $\mathbf{a}=(4,0,-1)$, $\mathbf{b}=(1,3,4)$, $\mathbf{c}=(-5,-3,-3)$. Do they form a right triangle? Area?

**Answer:** Yes. $\mathbf{a}\cdot\mathbf{b}=0$, and $|\mathbf{c}|=|\mathbf{a}+\mathbf{b}|$ so $\mathbf{c}$ closes the triangle. Area $=\frac12|\mathbf{a}\times\mathbf{b}|=10.5$.

### PYQ — 10 Mar 2022

1. Group A Q3 (2). $\mathbf{A}=5\mathbf{a}_x+\mathbf{a}_y+3\mathbf{a}_z$, $\mathbf{B}=2\mathbf{a}_x+2\mathbf{a}_y+2\mathbf{a}_z$. Projection of $\mathbf{A}$ on $\mathbf{B}$. Group B Q3 asks for $\mathbf{B}$ on $\mathbf{A}$.

**Answer:** $\mathbf{A}\cdot\mathbf{B}=18$, $|\mathbf{B}|=2\sqrt{3}$. Scalar projection $3\sqrt{3}$. Vector projection $\tfrac32\mathbf{B}=3\mathbf{a}_x+3\mathbf{a}_y+3\mathbf{a}_z$. The other way: $18/\sqrt{35}$ and $(18/35)\mathbf{A}$.

2. Group C Q3 (2). Same $\mathbf{A}$, $\mathbf{B}$, and $\mathbf{C}=7\mathbf{a}_x+7\mathbf{a}_y+\mathbf{a}_z$. Volume of the parallelepiped.

**Answer:** $\mathbf{B}\times\mathbf{C}=(-12,12,0)$, $\mathbf{A}\cdot(\mathbf{B}\times\mathbf{C})=-48$. Volume $48$.

3. Group D Q3 (2). $\mathbf{A}=5\mathbf{a}_x-\mathbf{a}_y+3\mathbf{a}_z$ and $\mathbf{B}=-2\mathbf{a}_x+2\mathbf{a}_y+4\mathbf{a}_z$ are the position vectors of $A$ and $B$. Unit vector from $A$ toward $B$.

**Answer:** $\mathbf{r}_{AB}=(-7,3,1)$, so $(-7\mathbf{a}_x+3\mathbf{a}_y+\mathbf{a}_z)/\sqrt{59}$.

---

## 2. Position and distance

![[sem3/04-emft/notes/figures/vc-position.svg]]

$$
\mathbf{r}_P=x\mathbf{a}_x+y\mathbf{a}_y+z\mathbf{a}_z,\qquad
\mathbf{r}_{PQ}=\mathbf{r}_Q-\mathbf{r}_P,\qquad
d=|\mathbf{r}_{PQ}|.
$$

Line through $P_1$ and $P_2$: $\mathbf{r}=\mathbf{r}_1+\lambda(\mathbf{r}_2-\mathbf{r}_1)$.

Shortest distance from point $P_4$ to the line through $P_1$ along $\mathbf{r}_{12}$:

$$
d=\frac{|\mathbf{r}_{12}\times\mathbf{r}_{14}|}{|\mathbf{r}_{12}|}.
$$

Two vectors are parallel when their cross product is $\mathbf{0}$. That is the collinear-points test.

### Worked — Sadiku Example 1.2

$P(0,2,4)$, $Q(-3,1,5)$.

$$
\mathbf{r}_P=2\mathbf{a}_y+4\mathbf{a}_z,\qquad
\mathbf{r}_{PQ}=-3\mathbf{a}_x-\mathbf{a}_y+\mathbf{a}_z,\qquad
PQ=\sqrt{11}=3.317.
$$

A vector of length $10$ parallel to $PQ$ uses the same unit vector:

$$
\mathbf{A}=\pm 10\,\frac{\mathbf{r}_{PQ}}{\sqrt{11}}=\pm(-9.045\mathbf{a}_x-3.015\mathbf{a}_y+3.015\mathbf{a}_z).
$$

### Worked — Sadiku Example 1.7

$P_1(5,2,-4)$, $P_2(1,1,2)$, $P_3(-3,0,8)$, $P_4(3,-1,0)$.

$$
\mathbf{r}_{12}=(-4,-1,6),\qquad \mathbf{r}_{13}=(-8,-2,12)=2\mathbf{r}_{12}.
$$

Cross product is $\mathbf{0}$, so the three points are collinear. On the line, $\mathbf{r}_{P_3}=\mathbf{r}_{P_1}+2\mathbf{r}_{12}$ gives $\lambda=2$.

Distance from $P_4$ to the line:

$$
\mathbf{r}_{14}=(-2,-3,4),\quad
\mathbf{r}_{12}\times\mathbf{r}_{14}=(14,4,10),\quad
d=\sqrt{312/53}=2.426.
$$

### Practice

1. Sadiku Practice 1.2. $P(1,-3,5)$, $Q(2,4,6)$, $R(0,3,8)$. Position vectors of $P$ and $R$, $\mathbf{r}_{QR}$, and $QR$.

**Answer:** $\mathbf{a}_x-3\mathbf{a}_y+5\mathbf{a}_z$ and $3\mathbf{a}_y+8\mathbf{a}_z$; $-2\mathbf{a}_x-\mathbf{a}_y+2\mathbf{a}_z$; $3$.

2. Sadiku Practice 1.7. $P_1(1,2,-3)$, $P_2(-4,0,5)$, $P_3(7,-1,2)$. Distance $P_1P_2$, the line, and the perpendicular distance from $P_3$ to that line.

**Answer:** $9.644$; $\mathbf{r}=(1-5\lambda)\mathbf{a}_x+2(1-\lambda)\mathbf{a}_y+(8\lambda-3)\mathbf{a}_z$; $8.2$.

### PYQ

1. 28 Feb 2023 Q2(b) (part of 6). Distance from $A(r=3,\theta=0.1\pi,\phi=1.2\pi)$ to $B(r=5,\theta=0.3\pi,\phi=1.6\pi)$.

**Answer:** Convert both to Cartesian, then $|\mathbf{r}_B-\mathbf{r}_A|=3.862$.

2. 10 Mar 2022 Group D Q4 (2). Position vectors $\mathbf{A}=5\mathbf{a}_x-\mathbf{a}_y+3\mathbf{a}_z$, $\mathbf{B}=-2\mathbf{a}_x+2\mathbf{a}_y+4\mathbf{a}_z$, $\mathbf{C}=3\mathbf{a}_y-4\mathbf{a}_z$. Perimeter of triangle $ABC$.

**Answer:** $|\mathbf{B}-\mathbf{A}|+|\mathbf{C}-\mathbf{B}|+|\mathbf{A}-\mathbf{C}|=\sqrt{59}+\sqrt{69}+\sqrt{90}=25.47$.

---

## 3. Cylindrical and spherical

![[sem3/04-emft/notes/figures/vc-coordinates.svg]]

| | Cartesian | Cylindrical $(\rho,\phi,z)$ | Spherical $(r,\theta,\phi)$ |
|--|--|--|--|
| ranges | all real | $\rho\ge 0$, $\phi\in[0,2\pi)$, $z\in\mathbb{R}$ | $r\ge 0$, $\theta\in[0,\pi]$, $\phi\in[0,2\pi)$ |
| to Cartesian | — | $x=\rho\cos\phi$, $y=\rho\sin\phi$ | $x=r\sin\theta\cos\phi$, $y=r\sin\theta\sin\phi$, $z=r\cos\theta$ |
| from Cartesian | — | $\rho=\sqrt{x^2+y^2}$, $\phi=\mathrm{atan2}(y,x)$ | $r=\sqrt{x^2+y^2+z^2}$, $\theta=\cos^{-1}(z/r)$ |
| $d\mathbf{l}$ | $dx\,\mathbf{a}_x+dy\,\mathbf{a}_y+dz\,\mathbf{a}_z$ | $d\rho\,\mathbf{a}_\rho+\rho\,d\phi\,\mathbf{a}_\phi+dz\,\mathbf{a}_z$ | $dr\,\mathbf{a}_r+r\,d\theta\,\mathbf{a}_\theta+r\sin\theta\,d\phi\,\mathbf{a}_\phi$ |
| $dv$ | $dx\,dy\,dz$ | $\rho\,d\rho\,d\phi\,dz$ | $r^2\sin\theta\,dr\,d\theta\,d\phi$ |

$\rho$ is distance from the $z$-axis. $r$ is distance from the origin. $\theta$ is measured from $+z$.

$$
\mathbf{a}_\rho=\cos\phi\,\mathbf{a}_x+\sin\phi\,\mathbf{a}_y,\qquad
\mathbf{a}_\phi=-\sin\phi\,\mathbf{a}_x+\cos\phi\,\mathbf{a}_y.
$$

$$
A_\rho=A_x\cos\phi+A_y\sin\phi,\qquad
A_\phi=-A_x\sin\phi+A_y\cos\phi.
$$

$$
\begin{aligned}
A_r&=A_x\sin\theta\cos\phi+A_y\sin\theta\sin\phi+A_z\cos\theta,\\
A_\theta&=A_x\cos\theta\cos\phi+A_y\cos\theta\sin\phi-A_z\sin\theta,\\
A_\phi&=-A_x\sin\phi+A_y\cos\phi.
\end{aligned}
$$

Dot products that are 1-mark traps: $\mathbf{a}_x\cdot\mathbf{a}_\rho=\cos\phi$, $\mathbf{a}_y\cdot\mathbf{a}_\rho=\sin\phi$, $\mathbf{a}_z\cdot\mathbf{a}_\rho=0$. Convert a vector **at a point** by plugging that point’s $\phi$ and $\theta$. Do not leave $\mathbf{a}_\rho$ and $\mathbf{a}_x$ in the same expression.

$\mathbf{a}_r=\mathbf{r}/r$, so $(C/r)\mathbf{a}_r=C(x\mathbf{a}_x+y\mathbf{a}_y+z\mathbf{a}_z)/r^2$.

### Worked — Sadiku Example 2.1

$P(-2,6,3)$, $\mathbf{A}=y\mathbf{a}_x+(x+z)\mathbf{a}_y$.

$$
\rho=\sqrt{40}=6.325,\quad \phi=\tan^{-1}(6/-2)=108.43^\circ
\quad\text{(second quadrant, not }-71.6^\circ\text{)}.
$$

$$
r=7,\qquad \theta=\cos^{-1}(3/7)=64.62^\circ.
$$

So $P(6.325,\,108.43^\circ,\,3)$ cylindrical and $P(7,\,64.62^\circ,\,108.43^\circ)$ spherical.

At $P$, Cartesian $\mathbf{A}=6\mathbf{a}_x+\mathbf{a}_y$. With $\cos\phi=-2/\sqrt{40}$ and $\sin\phi=6/\sqrt{40}$,

$$
\mathbf{A}=-0.9487\mathbf{a}_\rho-6.008\mathbf{a}_\phi
=-0.8571\mathbf{a}_r-0.4066\mathbf{a}_\theta-6.008\mathbf{a}_\phi.
$$

$|\mathbf{A}|=\sqrt{37}=6.083$ in all three systems. That is the check.

### Worked — Sadiku Practice 2.1(a), the quadrant cases

Convert $T(0,-4,3)$ and $S(-3,-4,-10)$.

$T$: $\rho=4$, $\phi=270^\circ$ (negative $y$-axis, not $-90^\circ$ if the range is $[0,2\pi)$), $z=3$. Spherical: $r=5$, $\theta=\cos^{-1}(3/5)=53.13^\circ$, $\phi=270^\circ$.

$S$: $\rho=5$, $\phi=\mathrm{atan2}(-4,-3)=233.1^\circ$ (third quadrant). $r=\sqrt{125}=11.18$, $\theta=\cos^{-1}(-10/11.18)=153.43^\circ$ because $z<0$ puts $\theta$ past $90^\circ$.

### Practice

1. Sadiku Practice 2.1(a), the remaining point. Convert $P(1,3,5)$ to cylindrical and spherical.

**Answer:** $(3.162,\,71.57^\circ,\,5)$ and $(5.916,\,32.31^\circ,\,71.57^\circ)$.

2. At $\phi=60^\circ$, express $\mathbf{A}=5\mathbf{a}_x+\mathbf{a}_y+3\mathbf{a}_z$ in cylindrical components. (Same vector as the 2022 mid, evaluated at a stated angle the way Sadiku Example 2.1 does.)

**Answer:** $A_\rho=5/2+\sqrt{3}/2$, $A_\phi=-5\sqrt{3}/2+1/2$, $A_z=3$.

### PYQ

1. 10 Mar 2022 Q1, all groups (1 each). $\mathbf{a}_x\cdot\mathbf{a}_\rho$, $\mathbf{a}_x\cdot\mathbf{a}_\phi$, $\mathbf{a}_y\cdot\mathbf{a}_\rho$, $\mathbf{a}_z\cdot\mathbf{a}_\rho$.

**Answer:** $\cos\phi$, $-\sin\phi$, $\sin\phi$, $0$.

2. Group A Q4 (2) and Group B Q4 (2). $\mathbf{A}=5\mathbf{a}_x+\mathbf{a}_y+3\mathbf{a}_z$ in cylindrical, then in spherical. Leave $\phi$ and $\theta$ in the answer. They did not give a point.

**Answer:** $A_\rho=5\cos\phi+\sin\phi$, $A_\phi=-5\sin\phi+\cos\phi$, $A_z=3$.

$$
\begin{aligned}
A_r&=(5\cos\phi+\sin\phi)\sin\theta+3\cos\theta,\\
A_\theta&=(5\cos\phi+\sin\phi)\cos\theta-3\sin\theta,\\
A_\phi&=-5\sin\phi+\cos\phi.
\end{aligned}
$$

3. Group A Q5 (3). $\mathbf{F}=10 r^{-1}\mathbf{a}_r$ in Cartesian. Group B Q5 is $\mathbf{F}=10\rho^{-1}\mathbf{a}_\rho$.

**Answer:** $\mathbf{a}_r=\mathbf{r}/r$, so $\mathbf{F}=10(x\mathbf{a}_x+y\mathbf{a}_y+z\mathbf{a}_z)/r^2$. The cylindrical one is $10(x\mathbf{a}_x+y\mathbf{a}_y)/(x^2+y^2)$.

4. Group C Q5 (3). $\mathbf{F}=2xyz\,\mathbf{a}_x-5(x+z)\mathbf{a}_z$ in cylindrical. Group D Q5 is $\mathbf{A}=(k/\rho^2)\mathbf{a}_\rho+5\sin 2\phi\,\mathbf{a}_z$ in Cartesian.

**Answer:** $F_\rho=2\rho^2 z\cos^2\phi\sin\phi$, $F_\phi=-2\rho^2 z\cos\phi\sin^2\phi$, $F_z=-5(\rho\cos\phi+z)$.

$$
\mathbf{A}=\frac{k(x\mathbf{a}_x+y\mathbf{a}_y)}{(x^2+y^2)^{3/2}}+\frac{10xy}{x^2+y^2}\mathbf{a}_z.
$$

5. 9 Sep 2026 Q1 (6). Transform the printed $\mathbf{Q}$ to cylindrical and to spherical. The photo is clearer than the text in [[sem3/04-emft/notes/midsem-2026|the mid note]]. Confirm the components before you start.

**Answer:** Replace $x,y,z$ with the coordinate formulas, then $Q_\rho,Q_\phi,Q_z$ and $Q_r,Q_\theta,Q_\phi$ from the rows in the table above, at that point’s $\phi$ and $\theta$. Do not leave $\mathbf{a}_x$ in the cylindrical answer.

---

## 4. Differential length, area, volume

![[sem3/04-emft/notes/figures/vc-differentials.svg]]

Build $d\mathbf{S}$ and $dv$ from $d\mathbf{l}$. The two factors in $d\mathbf{l}$ that lie in the surface multiply to give $dS$. The outward normal on the bottom cap of a cylinder is $-\mathbf{a}_z$.

| surface | $d\mathbf{S}$ |
|--|--|
| constant $x$ | $dy\,dz\,\mathbf{a}_x$ |
| cylinder $\rho=\mathrm{const}$ | $\rho\,d\phi\,dz\,\mathbf{a}_\rho$ |
| cylinder end cap | $\rho\,d\rho\,d\phi\,\mathbf{a}_z$ |
| sphere $r=\mathrm{const}$ | $r^2\sin\theta\,d\theta\,d\phi\,\mathbf{a}_r$ |
| cone $\theta=\mathrm{const}$ | $r\sin\theta\,dr\,d\phi\,\mathbf{a}_\theta$ |
| half-plane $\phi=\mathrm{const}$ | $r\,dr\,d\theta\,\mathbf{a}_\phi$ (spherical) or $d\rho\,dz\,\mathbf{a}_\phi$ (cylindrical) |

### Worked — Sadiku Example 3.1

Quarter cylinder: $A(5,0,0)$, $B(0,5,0)$, $C(0,5,10)$, $D(5,0,10)$. In cylindrical, $\rho=5$, $\phi$ from $0$ to $\pi/2$, $z$ from $0$ to $10$.

- $BC=\int dz=10$
- $CD=\int_0^{\pi/2}\rho\,d\phi=5\cdot\pi/2=2.5\pi$
- curved area $ABCD=\int_0^{\pi/2}\int_0^{10}5\,dz\,d\phi=25\pi$
- base $ABO=\int_0^{\pi/2}\int_0^5 \rho\,d\rho\,d\phi=6.25\pi$
- rectangular face $AOFD=\int_0^{10}\int_0^5 d\rho\,dz=50$
- volume $=\int_0^5\int_0^{\pi/2}\int_0^{10}\rho\,dz\,d\phi\,d\rho=62.5\pi$

The $\rho$ in $dv$ and in the curved $dS$ is the whole method.

### Worked — Sadiku Practice 3.1

Spherical block $3\le r\le 5$, $60^\circ\le\theta\le 90^\circ$, $45^\circ\le\phi\le 60^\circ$.

(a) Arc $DH$ at $r=3$, $\theta=90^\circ$, $\Delta\phi=15^\circ$: $r\sin\theta\,\Delta\phi=3\cdot\pi/12=0.7854$.

(c) Area of $r=3$:

$$
\int_{60^\circ}^{90^\circ}\int_{45^\circ}^{60^\circ} r^2\sin\theta\,d\phi\,d\theta
=9\cdot\frac12\cdot\frac{\pi}{12}=1.179.
$$

(e) Volume:

$$
\int_3^5 r^2\,dr\int_{60^\circ}^{90^\circ}\sin\theta\,d\theta\int_{45^\circ}^{60^\circ}d\phi
=\frac{98}{3}\cdot\frac12\cdot\frac{\pi}{12}=4.276.
$$

(b) $FG$ is the $\theta$-arc at $r=5$ over $30^\circ$: $5\cdot\pi/6=2.618$. (d) The $\phi=\mathrm{const}$ face is $\int r\,dr\,d\theta=4.189$.

### Practice

1. Repeat Example 3.1’s curved area if the quarter cylinder is only $0\le z\le 4$ and $\rho=2$, still $\phi\in[0,\pi/2]$.

**Answer:** $\int_0^{\pi/2}\int_0^4 2\,dz\,d\phi=4\pi$.

2. Volume of the spherical shell $2\le r\le 4$, full $\theta$ and $\phi$.

**Answer:** $\frac{4\pi}{3}(64-8)=\dfrac{224\pi}{3}$.

### PYQ

1. 28 Feb 2023 Q2 (6). Closed surface $3<r<5$, $0.1\pi<\theta<0.3\pi$, $1.2\pi<\phi<1.6\pi$. Volume, the distance in the previous section, and the total surface area.

**Answer:** $dv=r^2\sin\theta\,dr\,d\theta\,d\phi$ gives $14.91$. The six faces, two each of $r$, $\theta$, and $\phi$, sum to $36.81$.

2. 10 Mar 2022 Group C Q4 (2). Volume $4<\rho<6$, $30^\circ<\phi<60^\circ$, $2<z<5$.

**Answer:** $\int_4^6\rho\,d\rho=10$, $\Delta\phi=\pi/6$, $\Delta z=3$, so $5\pi$.

---

## 5. Line integral

![[sem3/04-emft/notes/figures/vc-line-path.svg]]

$$
\int_L\mathbf{A}\cdot d\mathbf{l}
=\int(A_x\,dx+A_y\,dy+A_z\,dz)
$$

and the cylindrical or spherical version with the $d\mathbf{l}$ from the table. On a segment, freeze the coordinates that do not change, and let the limits carry the direction. Closed line integral is the circulation.

### Worked — Sadiku Example 3.2

$\mathbf{F}=x^2\mathbf{a}_x-xz\mathbf{a}_y-y^2\mathbf{a}_z$ around the closed path on the unit cube:

1. $(1,0,0)\to(0,0,0)$: $y=z=0$, $\int_1^0 x^2\,dx=-1/3$
2. $(0,0,0)\to(0,1,0)$: $x=z=0$, $\mathbf{F}\cdot d\mathbf{l}=0$
3. $(0,1,0)\to(1,1,1)$: $y=1$, $z=x$, $\int_0^1(x^2-1)\,dx=-2/3$
4. $(1,1,1)\to(1,0,0)$: $x=1$, $z=y$, $\int_1^0(-y-y^2)\,dy=5/6$

$$
\oint\mathbf{F}\cdot d\mathbf{l}=-\frac13+0-\frac23+\frac56=-\frac16.
$$

### Worked — Sadiku Practice 3.2

$\mathbf{A}=\rho\cos\phi\,\mathbf{a}_\rho+z\sin\phi\,\mathbf{a}_z$ around the wedge $0\le\rho\le 2$, $0\le\phi\le 60^\circ$, $z=0$.

- $\phi=0$, $\rho:0\to 2$: $\int_0^2\rho\,d\rho=2$ ($\cos 0=1$)
- arc $\rho=2$: $d\mathbf{l}$ is along $\mathbf{a}_\phi$, and $\mathbf{A}$ has no $\mathbf{a}_\phi$ piece, so $0$
- $\phi=60^\circ$, $\rho:2\to 0$: $\int_2^0\rho\cos 60^\circ\,d\rho=-1$

Circulation $=1$.

### Practice

1. $\mathbf{F}=y\mathbf{a}_x+x\mathbf{a}_y$ from $(0,0,0)$ to $(1,1,0)$ along $y=x$, then along the path $(0,0)\to(1,0)\to(1,1)$. Same answer?

**Answer:** Both give $1$. On $y=x$, $\int_0^1 2x\,dx=1$. On the broken path, $\int y\,dx=0$ then $\int_0^1 1\,dy=1$. This $\mathbf{F}$ is $\nabla(xy)$, so the path cannot matter. If the two paths had disagreed, the field would not be a gradient.

2. Circulation of $\mathbf{A}=-\,y\mathbf{a}_x+x\mathbf{a}_y$ around the unit square $0\le x,y\le 1$, $z=0$, counterclockwise.

**Answer:** Each pair of sides contributes $1$. Total $2$.

### PYQ — 10 Mar 2022 Group A Q8, the line side (4)

$\mathbf{F}=xy\mathbf{a}_x-2x\mathbf{a}_y$ around the quarter circle of radius $3$ in the first quadrant of the $xy$-plane. The surface side is in the curl section. Both sides equal $-9-9\pi/2$.

**Answer:** Along $y=0$ from the origin to $(3,0)$, $\mathbf{F}\cdot d\mathbf{l}=0$. On the arc, $\rho=3$ and $d\mathbf{l}=\rho\,d\phi\,\mathbf{a}_\phi$, which integrates to $-9-9\pi/2$. Down $x=0$ from $(0,3)$ to the origin, $x=0$ so $\mathbf{F}=\mathbf{0}$.

---

## 6. Gradient

![[sem3/04-emft/notes/figures/vc-gradient.svg]]

$$
\nabla V=\frac{\partial V}{\partial x}\mathbf{a}_x+\frac{\partial V}{\partial y}\mathbf{a}_y+\frac{\partial V}{\partial z}\mathbf{a}_z.
$$

Cylindrical: $\partial_\rho V\,\mathbf{a}_\rho+(1/\rho)\partial_\phi V\,\mathbf{a}_\phi+\partial_z V\,\mathbf{a}_z$.

Spherical: $\partial_r V\,\mathbf{a}_r+(1/r)\partial_\theta V\,\mathbf{a}_\theta+(1/(r\sin\theta))\partial_\phi V\,\mathbf{a}_\phi$.

$dV=\nabla V\cdot d\mathbf{l}$. The directional derivative along a unit vector $\hat{\mathbf{a}}$ is $\nabla V\cdot\hat{\mathbf{a}}$. It is largest when $d\mathbf{l}\parallel\nabla V$, and that maximum value is $|\nabla V|$.

$\nabla$ of a vector, $\nabla\cdot$ of a scalar, and $\nabla\times$ of a scalar are not defined.

### Worked — Sadiku Example 3.3(a)(b)

(a) $V=e^{-z}\sin 2x\cosh y$

$$
\nabla V=e^{-z}\bigl(2\cos 2x\cosh y\,\mathbf{a}_x+\sin 2x\sinh y\,\mathbf{a}_y-\sin 2x\cosh y\,\mathbf{a}_z\bigr).
$$

(b) $U=\rho^2 z\cos 2\phi$

$$
\nabla U=2\rho z\cos 2\phi\,\mathbf{a}_\rho-2\rho z\sin 2\phi\,\mathbf{a}_\phi+\rho^2\cos 2\phi\,\mathbf{a}_z.
$$

The $\mathbf{a}_\phi$ term carries the $1/\rho$ from the operator times $\partial U/\partial\phi=-2\rho^2 z\sin 2\phi$.

### Worked — Sadiku Example 3.4

$W=x^2y^2+xyz$ at $(2,-1,0)$, direction $3\mathbf{a}_x+4\mathbf{a}_y+12\mathbf{a}_z$.

$$
\nabla W=(2xy^2+yz)\mathbf{a}_x+(2x^2y+xz)\mathbf{a}_y+xy\mathbf{a}_z.
$$

At the point, $\nabla W=4\mathbf{a}_x-8\mathbf{a}_y-2\mathbf{a}_z$. The direction has length $13$, so

$$
\frac{dW}{dl}=\frac{4\cdot 3+(-8)\cdot 4+(-2)\cdot 12}{13}=-\frac{44}{13}.
$$

### Practice

1. Sadiku Practice 3.3(a). $U=x^2y+xyz$. Find $\nabla U$.

**Answer:** $y(2x+z)\mathbf{a}_x+x(x+z)\mathbf{a}_y+xy\mathbf{a}_z$.

2. Sadiku Practice 3.4. $\Phi=xy+yz+xz$. Gradient at $(1,2,3)$, and the directional derivative there toward $(3,4,4)$.

**Answer:** $5\mathbf{a}_x+4\mathbf{a}_y+3\mathbf{a}_z$. Displacement is $(2,2,1)$, unit vector over $3$, derivative $=7$.

### PYQ — 10 Mar 2022 Group A Q2 and Group B Q2 (1 each)

Gradient of a vector, and divergence of a scalar.

**Answer:** Both are not defined. Curl of a scalar (Group D Q2) is not defined either.

---

## 7. Divergence and the divergence theorem

![[sem3/04-emft/notes/figures/vc-divergence.svg]]

$$
\nabla\cdot\mathbf{A}=\lim_{\Delta v\to 0}\frac{\oint\mathbf{A}\cdot d\mathbf{S}}{\Delta v}.
$$

Cartesian: $\partial_x A_x+\partial_y A_y+\partial_z A_z$.

Cylindrical: $\dfrac{1}{\rho}\partial_\rho(\rho A_\rho)+\dfrac{1}{\rho}\partial_\phi A_\phi+\partial_z A_z$.

Spherical: $\dfrac{1}{r^2}\partial_r(r^2 A_r)+\dfrac{1}{r\sin\theta}\partial_\theta(\sin\theta\,A_\theta)+\dfrac{1}{r\sin\theta}\partial_\phi A_\phi$.

$$
\oint_S\mathbf{A}\cdot d\mathbf{S}=\int_v(\nabla\cdot\mathbf{A})\,dv.
$$

$\nabla\cdot(\nabla\times\mathbf{A})=0$. Divergence of a scalar is not defined. For a closed surface with no symmetry, compute the volume integral of the divergence. Outward $d\mathbf{S}$ on the bottom face is $-dS\,\mathbf{a}_z$.

### Worked — Sadiku Example 3.6(a)(b)

(a) $\mathbf{P}=x^2yz\,\mathbf{a}_x+xz\,\mathbf{a}_z$

$$
\nabla\cdot\mathbf{P}=2xyz+x.
$$

(b) $\mathbf{Q}=\rho\sin\phi\,\mathbf{a}_\rho+\rho^2 z\,\mathbf{a}_\phi+z\cos\phi\,\mathbf{a}_z$

$$
\nabla\cdot\mathbf{Q}=\frac{1}{\rho}\frac{\partial}{\partial\rho}(\rho^2\sin\phi)+\cos\phi=2\sin\phi+\cos\phi.
$$

The $\mathbf{a}_\phi$ term died because $Q_\phi$ does not depend on $\phi$.

### Worked — Sadiku Example 3.7

$\mathbf{G}=10e^{-2z}(\rho\mathbf{a}_\rho+\mathbf{a}_z)$. Flux out of the closed cylinder $\rho=1$, $0\le z\le 1$.

Side: $G_\rho$ at $\rho=1$ is $10e^{-2z}$, $dS=\rho\,d\phi\,dz$, so

$$
\int_0^{2\pi}\int_0^1 10e^{-2z}\,dz\,d\phi=10\pi(1-e^{-2}).
$$

Top ($z=1$, $d\mathbf{S}=+\mathbf{a}_z$): $10e^{-2}\cdot\pi$. Bottom ($z=0$, $d\mathbf{S}=-\mathbf{a}_z$): $-10\pi$.

Total flux $=10\pi e^{-2}+10\pi(1-e^{-2})-10\pi=0$.

By the theorem: $\nabla\cdot\mathbf{G}=(1/\rho)\partial_\rho(\rho\cdot 10e^{-2z}\rho)+\partial_z(10e^{-2z})=20e^{-2z}-20e^{-2z}=0$, so the volume integral is $0$.

### Practice

1. Sadiku Practice 3.6(a)(b). $\mathbf{A}=yz\mathbf{a}_x+4xy\mathbf{a}_y+y\mathbf{a}_z$ at $(1,-2,3)$. $\mathbf{B}=\rho z\sin\phi\,\mathbf{a}_\rho+3\rho z^2\cos\phi\,\mathbf{a}_\phi$ at $(5,\pi/2,1)$.

**Answer:** $\nabla\cdot\mathbf{A}=4x$, value $4$. $\nabla\cdot\mathbf{B}=(2-3z)z\sin\phi$, value $-1$.

2. Flux of $\mathbf{D}=x\mathbf{a}_x$ out of the cube $0\le x,y,z\le 1$.

**Answer:** $\nabla\cdot\mathbf{D}=1$, so $\int dv=1$. Directly: only the face $x=1$ contributes, $\int_0^1\int_0^1 1\,dy\,dz=1$.

### PYQ

1. 28 Feb 2023 Q3 (6). $\mathbf{D}=2x(1+z^2)\mathbf{a}_x+2x^2 z\mathbf{a}_z\ \mathrm{nC/m}^2$. Find $\rho_v$, and the flux through $z=1$, $0<x<2$, $0<y<3$.

**Answer:** $\rho_v=2(1+z^2)+2x^2\ \mathrm{nC/m}^3$. On that rectangle $D_z=2x^2$, so $\Psi=3\int_0^2 2x^2\,dx=16\ \mathrm{nC}$.

2. 10 Mar 2022 Group B Q9 (4). $\mathbf{D}=3y^2\mathbf{a}_x+3x^2 y\mathbf{a}_y+5\mathbf{a}_z$. Total charge in $0<x,y,z<2$ by the six faces.

**Answer:** Faces $x=0$ and $x=2$ cancel. $D_z$ cancels top and bottom. Only $y=2$ survives: $\int_0^2\int_0^2 6x^2\,dx\,dz=32\ \mathrm{C}$. Same as $\int 3x^2\,dv$.

3. Group D Q9 (4). $\mathbf{G}=5\sin^2\theta\cos^2\phi\,\mathbf{a}_r$. Both sides of the divergence theorem on $r\le 2$.

**Answer:** $\nabla\cdot\mathbf{G}=(10/r)\sin^2\theta\cos^2\phi$. Either side is $80\pi/3$.

4. 2 May 2023 Q10 (5). $\mathbf{D}=2\rho(z+1)\cos\phi\,\mathbf{a}_\rho-\rho(z+1)\sin\phi\,\mathbf{a}_\phi+\rho^2\cos\phi\,\mathbf{a}_z\ \mu\mathrm{C/m}^2$ on $0<\rho<2$, $0<\phi<\pi/2$, $0<z<4$. Charge density, total charge, and the flux check.

**Answer:** $\nabla\cdot\mathbf{D}=3(z+1)\cos\phi\ \mu\mathrm{C/m}^3$. $\int(\nabla\cdot\mathbf{D})\,dv=72\ \mu\mathrm{C}$, which is also the outward flux.

5. Group C Q2 (1). Approximate divergence of the velocity of water or oil.

**Answer:** $0$. A liquid is treated as incompressible.

---

## 8. Curl and Stokes

![[sem3/04-emft/notes/figures/vc-stokes.svg]]

$$
(\nabla\times\mathbf{A})\cdot\mathbf{a}_n=\lim_{\Delta S\to 0}\frac{\oint\mathbf{A}\cdot d\mathbf{l}}{\Delta S}.
$$

$$
\nabla\times\mathbf{A}=
\begin{vmatrix}
\mathbf{a}_x&\mathbf{a}_y&\mathbf{a}_z\\
\partial_x&\partial_y&\partial_z\\
A_x&A_y&A_z
\end{vmatrix}
,\qquad
\nabla\times\mathbf{A}\big|_{\mathrm{cyl}}=\frac{1}{\rho}
\begin{vmatrix}
\mathbf{a}_\rho&\rho\mathbf{a}_\phi&\mathbf{a}_z\\
\partial_\rho&\partial_\phi&\partial_z\\
A_\rho&\rho A_\phi&A_z
\end{vmatrix}.
$$

Spherical:

$$
\nabla\times\mathbf{A}=\frac{1}{r^2\sin\theta}
\begin{vmatrix}
\mathbf{a}_r&r\mathbf{a}_\theta&r\sin\theta\,\mathbf{a}_\phi\\
\partial_r&\partial_\theta&\partial_\phi\\
A_r&r A_\theta&r\sin\theta\,A_\phi
\end{vmatrix}.
$$

$$
\oint_L\mathbf{A}\cdot d\mathbf{l}=\iint_S(\nabla\times\mathbf{A})\cdot d\mathbf{S}.
$$

Right-hand rule: fingers along $d\mathbf{l}$, thumb along $d\mathbf{S}$. $\nabla\times(\nabla V)=\mathbf{0}$. Curl of a scalar is not defined.

### Worked — Sadiku Example 3.8(a)

$\mathbf{P}=x^2yz\,\mathbf{a}_x+xz\,\mathbf{a}_z$ from Example 3.6.

$$
\nabla\times\mathbf{P}=(x^2y-z)\mathbf{a}_y-x^2z\mathbf{a}_z.
$$

The $y$ component is $\partial P_x/\partial z-\partial P_z/\partial x=x^2y-z$, with the determinant sign.

### Worked — Sadiku Example 3.9

$\mathbf{A}=\rho\cos\phi\,\mathbf{a}_\rho+\sin\phi\,\mathbf{a}_\phi$ around $\rho$ from $2$ to $5$, $\phi$ from $30^\circ$ to $60^\circ$, $z=0$.

$$
\begin{aligned}
ab\ (\rho=2,\ \phi:60^\circ\to 30^\circ)&: \int 2\sin\phi\,d\phi=1-\sqrt{3},\\
bc\ (\phi=30^\circ,\ \rho:2\to 5)&: \cos 30^\circ\int_2^5\rho\,d\rho=\dfrac{21\sqrt{3}}{4},\\
cd\ (\rho=5,\ \phi:30^\circ\to 60^\circ)&: \dfrac{5}{2}(\sqrt{3}-1),\\
da\ (\phi=60^\circ,\ \rho:5\to 2)&: -\dfrac{21}{4}.
\end{aligned}
$$

$$
\oint\mathbf{A}\cdot d\mathbf{l}=\frac{27}{4}(\sqrt{3}-1)=4.941.
$$

Stokes: $(\nabla\times\mathbf{A})_z=(1+\rho)\sin\phi/\rho$ times the $\rho$ in $dS$ leaves the integrand $(1+\rho)\sin\phi$.

$$
\int_{30^\circ}^{60^\circ}\int_2^5(1+\rho)\sin\phi\,d\rho\,d\phi=\frac{27}{4}(\sqrt{3}-1).
$$

### Practice

1. Sadiku Practice 3.8(a). Curl of $\mathbf{A}=yz\mathbf{a}_x+4xy\mathbf{a}_y+y\mathbf{a}_z$, then the value at $(1,-2,3)$.

**Answer:** $\mathbf{a}_x+y\mathbf{a}_y+(4y-z)\mathbf{a}_z$; $\mathbf{a}_x-2\mathbf{a}_y-11\mathbf{a}_z$.

2. Confirm Practice 3.2 with Stokes. $\mathbf{A}=\rho\cos\phi\,\mathbf{a}_\rho+z\sin\phi\,\mathbf{a}_z$ on $z=0$, $0\le\rho\le 2$, $0\le\phi\le\pi/3$.

**Answer:** $(\nabla\times\mathbf{A})_z=\sin\phi$. $\int_0^{\pi/3}\int_0^2\sin\phi\,\rho\,d\rho\,d\phi=1$.

### PYQ

1. 10 Mar 2022 Group A Q8 (4), the surface side. Same quarter disk as the line section.

**Answer:** $\nabla\times\mathbf{F}=(-2-x)\mathbf{a}_z$. With $x=\rho\cos\phi$ and $d\mathbf{S}=\rho\,d\rho\,d\phi\,\mathbf{a}_z$,

$$
\int_0^{\pi/2}\int_0^3(-2-\rho\cos\phi)\rho\,d\rho\,d\phi=-9-\frac{9\pi}{2}.
$$

2. Group B Q6 (4). $\mathbf{F}=(3y-c_1 z)\mathbf{a}_x+(c_2 x-2z)\mathbf{a}_y-(c_3 y+z)\mathbf{a}_z$. Find the constants that make $\mathbf{F}$ irrotational, then $V$ with $\mathbf{F}=-\nabla V$.

**Answer:** $\nabla\times\mathbf{F}=\mathbf{0}$ forces $c_1=0$, $c_2=3$, $c_3=2$. Then $V=-3xy+2yz+z^2/2+\mathrm{const}$.

---

## 9. Laplacian

![[sem3/04-emft/notes/figures/vc-laplace.svg]]

$$
\nabla^2 V=\nabla\cdot(\nabla V).
$$

Cartesian: $\partial_{xx}V+\partial_{yy}V+\partial_{zz}V$.

$$
\text{cyl: }\frac{1}{\rho}\partial_\rho(\rho\partial_\rho V)+\frac{1}{\rho^2}\partial_{\phi\phi}V+\partial_{zz}V.
$$

$$
\text{sph: }\frac{1}{r^2}\partial_r(r^2\partial_r V)+\frac{1}{r^2\sin\theta}\partial_\theta(\sin\theta\,\partial_\theta V)+\frac{1}{r^2\sin^2\theta}\partial_{\phi\phi}V.
$$

Poisson and Laplace, the electrostatic versions:

$$
\nabla^2 V=-\rho_v/\varepsilon,\qquad \rho_v=0\Rightarrow\nabla^2 V=0.
$$

### Worked — Sadiku Example 3.11(a)

$V=e^{-z}\sin 2x\cosh y$. Second derivatives:

$$
\partial_{xx}V=-4e^{-z}\sin 2x\cosh y,\quad
\partial_{yy}V=e^{-z}\sin 2x\cosh y,\quad
\partial_{zz}V=e^{-z}\sin 2x\cosh y.
$$

$$
\nabla^2 V=-2e^{-z}\sin 2x\cosh y.
$$

### Worked — Sadiku Example 3.11(b)

$U=\rho^2 z\cos 2\phi$.

$$
\frac{1}{\rho}\partial_\rho(\rho\cdot 2\rho z\cos 2\phi)=4z\cos 2\phi,\qquad
\frac{1}{\rho^2}\partial_{\phi\phi}U=-4z\cos 2\phi,\qquad
\partial_{zz}U=0.
$$

$\nabla^2 U=0$. The field is harmonic even though it is not constant.

### Practice

1. Laplacian of Sadiku Practice 3.3(a), $U=x^2y+xyz$.

**Answer:** $\nabla^2 U=2y$.

2. Which of $V_1=x^2-y^2$ and $V_2=x^2+y^2$ can be an electrostatic potential in charge-free space?

**Answer:** $\nabla^2 V_1=0$, so $V_1$ can. $\nabla^2 V_2=4$, so $V_2$ needs $\rho_v=-4\varepsilon$.

### PYQ — 10 Mar 2022 Group A Q7 (4)

$V=x^2 y z+A y^3 z$. Find $A$ so that Laplace’s equation holds, then $\mathbf{E}$ at $(2,1,-1)$.

**Answer:** $\nabla^2 V=2yz+6Ayz=0$ gives $A=-1/3$.

$$
\mathbf{E}=-\nabla V=4\mathbf{a}_x+3\mathbf{a}_y-\frac{11}{3}\mathbf{a}_z\ \mathrm{V/m}.
$$

Group B Q7 asks how $\varepsilon$ must behave in charge-free non-homogeneous space. Plain $\nabla^2 V=0$ needs constant $\varepsilon$. The real equation there is $\nabla\cdot(\varepsilon\nabla V)=0$.

---

## 10. Coulomb and point-charge field

![[sem3/04-emft/notes/figures/vc-coulomb.svg]]

$$
\mathbf{F}_{12}=\frac{1}{4\pi\varepsilon_0}\frac{Q_1Q_2}{R_{12}^2}\mathbf{a}_{12},\qquad
\mathbf{a}_{12}=\frac{\mathbf{r}_2-\mathbf{r}_1}{|\mathbf{r}_2-\mathbf{r}_1|}.
$$

$\mathbf{a}_{12}$ points from the source charge toward the charge that feels the force. Like charges repel.

$$
\mathbf{E}=\frac{\mathbf{F}}{Q_t}=\frac{1}{4\pi\varepsilon_0}\frac{Q}{R^2}\mathbf{a}_R
=\frac{1}{4\pi\varepsilon_0}\sum_k\frac{Q_k(\mathbf{r}-\mathbf{r}_k)}{|\mathbf{r}-\mathbf{r}_k|^3}.
$$

Superpose vectors. Add magnitudes only when symmetry has already killed the other components.

### Worked — Sadiku Example 4.1

$Q_1=1\,\mathrm{mC}$ at $(3,2,-1)$, $Q_2=-2\,\mathrm{mC}$ at $(-1,-1,4)$, test charge $Q=10\,\mathrm{nC}$ at $(0,3,1)$.

$$
\mathbf{R}_1=(-3,1,2),\ |\mathbf{R}_1|^3=14^{3/2},\qquad
\mathbf{R}_2=(1,4,-3),\ |\mathbf{R}_2|^3=26^{3/2}.
$$

$$
\mathbf{F}=9\times 10^9\cdot 10^{-9}\left(
\frac{10^{-3}\mathbf{R}_1}{14^{3/2}}+\frac{-2\times 10^{-3}\mathbf{R}_2}{26^{3/2}}
\right)
$$

$$
\mathbf{F}=-6.512\mathbf{a}_x-3.713\mathbf{a}_y+7.509\mathbf{a}_z\ \mathrm{mN}.
$$

$$
\mathbf{E}=\mathbf{F}/Q=-651.2\mathbf{a}_x-371.3\mathbf{a}_y+750.9\mathbf{a}_z\ \mathrm{kV/m}.
$$

Dividing by $10\,\mathrm{nC}$ turns mN into units of $10^5\,\mathrm{V/m}$.

### Worked — Sadiku Practice 4.1

$5\,\mathrm{nC}$ at $(2,0,4)$, $-2\,\mathrm{nC}$ at $(-3,0,5)$, test $1\,\mathrm{nC}$ at $(1,-3,7)$.

$$
\mathbf{R}_1=(-1,-3,3),\quad \mathbf{R}_2=(4,-3,2).
$$

$$
\mathbf{F}=9\times 10^9\cdot 10^{-18}\left(
\frac{5\mathbf{R}_1}{19^{3/2}}-\frac{2\mathbf{R}_2}{29^{3/2}}
\right)
=-1.004\mathbf{a}_x-1.284\mathbf{a}_y+1.400\mathbf{a}_z\ \mathrm{nN}.
$$

Because the test charge is $1\,\mathrm{nC}$, $\mathbf{E}$ has the same coefficients in V/m.

### Practice

1. Force on $Q_1=5\,\mu\mathrm{C}$ at $(3,2,1)$ due to $Q_2=-4\,\mu\mathrm{C}$ at $(-4,0,6)$. Sadiku Problem 4.1.

**Answer:** $\mathbf{R}_{21}=(7,2,-5)$, $|\mathbf{R}|=\sqrt{78}$.

$$
\mathbf{F}=\frac{9\times 10^9(5\times 10^{-6})(-4\times 10^{-6})}{78^{3/2}}(7,2,-5)
=-1.829\mathbf{a}_x-0.523\mathbf{a}_y+1.307\mathbf{a}_z\ \mathrm{mN}.
$$

2. Sadiku Problem 4.4. $+Q$ and $+3Q$ are $2\,\mathrm{m}$ apart. Find the charge that puts the whole system in equilibrium, and where it sits.

**Answer:** Between them, $\sqrt{3}-1\,\mathrm{m}$ from $+Q$ (closer to the smaller charge). There the two fields cancel, so that is the only place a third charge feels no force. Its value, fixed by the force on $+Q$, is

$$
q=-\frac{3}{2}(2-\sqrt{3})\,Q.
$$

Like charges: the null lies between them. Opposite charges: the null lies outside, beside the smaller one.

### PYQ

1. 9 Sep 2026 Q2 (6). Three equal charges $+Q$ sit at the corners of an equilateral triangle of side $a$. What charge at the centre holds them in equilibrium?

**Answer:** The centre-to-corner distance is $a/\sqrt{3}$. The other two corners push one charge outward with resultant $9\times 10^9\,Q^2\sqrt{3}/a^2$. The centre charge must pull back:

$$
q=-Q/\sqrt{3}.
$$

The centre charge itself is already in equilibrium by symmetry.

2. 10 Mar 2022 Group D Q8 (4). $Q_1=10\,\mu\mathrm{C}$ at $(0,-4,0)$, $Q_2=20\,\mathrm{nC}$ at $(0,0,4)$. Where does a $30\,\mathrm{nC}$ charge make $\mathbf{E}=\mathbf{0}$ at the origin?

**Answer:** $\mathbf{E}$ at the origin from the first two charges is $k(6.25\times 10^{-7}\mathbf{a}_y-1.25\times 10^{-9}\mathbf{a}_z)$. The $30\,\mathrm{nC}$ charge sits $0.219\,\mathrm{m}$ from the origin, in that same direction.

---

## 11. Continuous charge

![[sem3/04-emft/notes/figures/vc-ring-sheet.svg]]

$$
Q=\int\rho_L\,dl=\int\rho_S\,dS=\int\rho_v\,dv,
$$

$$
\mathbf{E}=\frac{1}{4\pi\varepsilon_0}\int\frac{dq}{R^2}\mathbf{a}_R,\qquad
\mathbf{R}=\mathbf{r}-\mathbf{r}'.
$$

$\rho_L$ in C/m, $\rho_S$ in C/m$^2$, $\rho_v$ in C/m$^3$. If a transverse component is an odd function over a symmetric source, it integrates to $0$. Keep the component along the axis of symmetry.

### Worked — Sadiku Example 4.4

Ring, radius $a$, uniform $\rho_L$, in the $xy$-plane. Field on the axis at $(0,0,h)$.

$R=\sqrt{h^2+a^2}$ is constant. Every $d\mathbf{E}$ leans up by $\cos\alpha=h/R$. The horizontal pieces cancel around the ring. $Q_\mathrm{ring}=2\pi a\rho_L$, so

$$
E_z=\frac{1}{4\pi\varepsilon_0}\frac{Q_\mathrm{ring}}{R^2}\cdot\frac{h}{R}
=\frac{\rho_L a h}{2\varepsilon_0(h^2+a^2)^{3/2}}.
$$

$$
\mathbf{E}(0,0,h)=\frac{\rho_L ah}{2\varepsilon_0(h^2+a^2)^{3/2}}\mathbf{a}_z.
$$

As $h\gg a$ this becomes the point-charge field of the whole ring.

### Worked — Sadiku Example 4.5

Sheet $0\le x\le 1$, $0\le y\le 1$, $z=0$, $\rho_S=xy(x^2+y^2+25)^{3/2}\,\mathrm{nC/m}^2$.

(a) Integrate in $x$ first with $u=x^2$:

$$
Q=\frac{1}{35}\left[27^{7/2}-2\cdot 26^{7/2}+25^{7/2}\right]=33.15\,\mathrm{nC}.
$$

(b) At $(0,0,5)$, $\mathbf{R}=(-x,-y,5)$ and $|\mathbf{R}|^3=(x^2+y^2+25)^{3/2}$, so $\rho_S\mathbf{R}/|\mathbf{R}|^3$ collapses to $xy(-x,-y,5)\,\mathrm{nC/m}^2$:

$$
\mathbf{E}=9\times 10^9\cdot 10^{-9}\int_0^1\int_0^1(-x^2 y,\,-xy^2,\,5xy)\,dx\,dy
=(-1.5,-1.5,11.25)\,\mathrm{V/m}.
$$

(c) Force on $-1\,\mathrm{mC}$ at that point: $\mathbf{F}=Q\mathbf{E}=(1.5,\,1.5,\,-11.25)\,\mathrm{mN}$.

### Practice

1. Total charge on the line $0\le x\le 5\,\mathrm{m}$ if $\rho_L=12x^2\,\mathrm{mC/m}$. Sadiku Problem 4.5(a).

**Answer:** $\int_0^5 12x^2\,dx=500\,\mathrm{mC}$.

2. A disk of radius $a$ in the $xy$-plane carries uniform $\rho_S$. Write $E_z$ at $(0,0,h)$. This is Sadiku Practice 4.4’s setup; the integral is the ring result with $\rho_L\,a\,d\phi$ replaced by $\rho_S\rho'\,d\rho'\,d\phi$.

**Answer:**

$$
E_z=\frac{\rho_S}{2\varepsilon_0}\left(\frac{h}{|h|}-\frac{h}{\sqrt{h^2+a^2}}\right).
$$

For $h>0$ the sign is positive. As $a\to\infty$, $E_z\to\rho_S/(2\varepsilon_0)$.

### PYQ

1. 10 Mar 2022 Group C Q8 (4). $\rho_{L1}=15\,\mathrm{nC/m}$ on the line $y=-1$, $z=0$, parallel to $x$. $\rho_{L2}=-15\,\mathrm{nC/m}$ on $y=1$, $z=0$. Find $\mathbf{E}$ on $y=0$, as a function of $z$.

**Answer:** The two distances are both $\sqrt{1+z^2}$. The $z$ pieces cancel and the $y$ pieces add:

$$
\mathbf{E}=\frac{540}{1+z^2}\mathbf{a}_y\ \mathrm{V/m}.
$$

2. Group B Q8 (4). $\rho_L=24\,\mathrm{nC/m}$ on $y=1$, $z=2$, parallel to $x$. $\mathbf{E}$ at $P(6,-1,3)$, and the point charge at $Q(-3,4,1)$ that makes $E_y=0$ at $P$.

**Answer:** $\mathbf{E}=-172.8\mathbf{a}_y+86.4\mathbf{a}_z\ \mathrm{V/m}$. The point charge is $-4.43\,\mu\mathrm{C}$.

3. Group D Q6 (4). Force on $5\,\mathrm{nC}$ at $(0,0,5)$ from $5\,\mathrm{mC}$ spread uniformly on the disk $\rho\le 1$, $z=0$.

**Answer:** Use the disk formula above with $h=5$, $a=1$. $\mathbf{F}=8.73\mathbf{a}_z\ \mathrm{mN}$.

4. Group A Q9(a) (part of 4). $\rho_S=5\rho/(\rho^2+1)\ \mathrm{nC/m}^2$ on $z=2$, $\rho<5$, and $0$ outside that disk. Flux off the disk.

**Answer:** $Q=\int\rho_S\,dS=10\pi(5-\tan^{-1}5)=113.9\,\mathrm{nC}$. That is the total flux leaving the charged disk. The charge inside $\rho<3$ is $10\pi(3-\tan^{-1}3)=55.0\,\mathrm{nC}$, which is the flux out of any closed surface around it. Part (b) asks only the curved wall of $\rho=3$, so the caps still have to be subtracted.

5. Group A Q6 (4). Three infinite lines, each $\rho_L=2\,\mathrm{pC/m}$, parallel to $z$ and a distance $b$ apart. $\mathbf{E}$ at the printed point $P$ on the $y$-axis, $y=a$, with $a=b=1$.

**Answer:** Three copies of $\rho_L/(2\pi\varepsilon_0\rho)\,\mathbf{a}_\rho$, one per line. Read the three perpendicular distances and the three $\mathbf{a}_\rho$ off the figure, then add. It is not one $1/R^2$ term.

6. 28 Feb 2023 Q1 (6) and 9 Sep 2026 Q4 (12). Three distributions in the $z=0$ plane, potential at $P(0,0,5)$. The 2023 line is $\rho_L=\pi\,\mathrm{nC/m}$ from $(0,4,0)$ to $(0,6,0)$. The arc and the sector use the angles printed on the figure (10° and 20° on the 2023 sheet; check the 2026 photo before using its labels).

**Answer:** Line charge $Q=2\pi\,\mathrm{nC}$. Its potential at $P$ is

$$
V=9\pi\ln\frac{6+\sqrt{61}}{4+\sqrt{41}}=8.01\,\mathrm{V}.
$$

Arc: $Q=\rho_L\rho\,\Delta\phi$ and $V=9\times 10^9\,Q\times 10^{-9}/R$ only if $R$ is constant on the arc; here $R=\sqrt{\rho^2+25}$. Sector: $Q=\rho_S\int\rho\,d\rho\,d\phi$, then the same $1/R$ integral. Add the three scalars.

---

## 12. $\mathbf{D}$ and Gauss’s law

![[sem3/04-emft/notes/figures/vc-gauss.svg]]

$$
\mathbf{D}=\varepsilon_0\mathbf{E}+\mathbf{P}=\varepsilon\mathbf{E}=\varepsilon_0\varepsilon_r\mathbf{E}
\quad\text{(linear medium)}.
$$

In free space $\mathbf{D}=\varepsilon_0\mathbf{E}$.

$$
\oint_S\mathbf{D}\cdot d\mathbf{S}=Q_{\mathrm{enc,free}},\qquad \nabla\cdot\mathbf{D}=\rho_v.
$$

Use a Gaussian surface only when symmetry makes $D_n$ constant on it and zero, or perpendicular, on the rest.

| source | surface | $\mathbf{D}$ |
|--|--|--|
| point $Q$, or outside a sphere of total $Q$ | sphere | $\dfrac{Q}{4\pi r^2}\mathbf{a}_r$ |
| uniform ball $\rho_v$, $r<a$ | sphere | $\dfrac{\rho_v r}{3}\mathbf{a}_r$ |
| infinite line $\rho_L$ | cylinder | $\dfrac{\rho_L}{2\pi\rho}\mathbf{a}_\rho$ |
| infinite cylinder, uniform $\rho_v$, inside | cylinder | $\dfrac{\rho_v\rho}{2}\mathbf{a}_\rho$ |
| infinite sheet $\rho_S$ | pillbox | $\dfrac{\rho_S}{2}\mathbf{a}_n$ on each side |

Then $\mathbf{E}=\mathbf{D}/\varepsilon$. Infinite line: $\mathbf{E}=\rho_L/(2\pi\varepsilon_0\rho)\,\mathbf{a}_\rho$. Infinite sheet: $\mathbf{E}=\rho_S/(2\varepsilon_0)\,\mathbf{a}_n$.

### Worked — Sadiku Example 4.8

$\mathbf{D}=z\rho\cos^2\phi\,\mathbf{a}_z$. Charge density, and total charge in $\rho\le 1$, $-2\le z\le 2$.

$$
\rho_v=\nabla\cdot\mathbf{D}=\partial_z D_z=\rho\cos^2\phi.
$$

At $(1,\pi/4,3)$, $\rho_v=1\cdot\tfrac12=0.5\,\mathrm{C/m}^3$.

$$
Q=\int_{-2}^{2}\int_0^{2\pi}\int_0^1 \rho\cos^2\phi\cdot\rho\,d\rho\,d\phi\,dz
=4\cdot\pi\cdot\frac13=\frac{4\pi}{3}\,\mathrm{C}.
$$

Same answer from flux. $D_\rho=0$, so the curved wall contributes nothing. Top ($z=2$) and bottom ($z=-2$, outward $-\mathbf{a}_z$, and $D_z$ is also negative) each give $2\pi/3$.

### Worked — Sadiku Example 4.9

$$
\rho_v=\begin{cases}\rho_0 r/R,&0\le r\le R\\0,&r>R\end{cases}
\qquad\text{(free space).}
$$

$r<R$: the $\theta$ and $\phi$ integrals give $4\pi$, and

$$
Q_\mathrm{enc}=\int_0^r\frac{\rho_0 r'}{R}4\pi r'^2\,dr'=\frac{\pi\rho_0 r^4}{R}.
$$

$$
\varepsilon_0 E_r\,4\pi r^2=Q_\mathrm{enc}
\Rightarrow
\mathbf{E}=\frac{\rho_0 r^2}{4\varepsilon_0 R}\mathbf{a}_r.
$$

$r>R$: replace the upper limit by $R$, so $Q_\mathrm{tot}=\pi\rho_0 R^3$ and

$$
\mathbf{E}=\frac{\rho_0 R^3}{4\varepsilon_0 r^2}\mathbf{a}_r.
$$

### Practice

1. Sadiku Practice 4.9. $\rho_v=2r\,\mathrm{nC/m}^3$ for $0\le r\le 10\,\mathrm{m}$, zero outside. $\mathbf{E}$ at $r=2$ and at $r=12$.

**Answer:** $Q(r=2)=32\pi\,\mathrm{nC}$, so $\mathbf{E}=226\mathbf{a}_r\,\mathrm{V/m}$. Total $Q=2\pi\times 10^{-5}\,\mathrm{C}$, so at $r=12$, $\mathbf{E}=3.927\mathbf{a}_r\,\mathrm{kV/m}$.

2. Sadiku Problem 4.17. $\mathbf{E}=xy\mathbf{a}_x+x^2\mathbf{a}_y$ in free space. Find $\mathbf{D}$ and $\rho_v$.

**Answer:** $\mathbf{D}=\varepsilon_0(xy\mathbf{a}_x+x^2\mathbf{a}_y)$. $\rho_v=\nabla\cdot\mathbf{D}=\varepsilon_0 y$. The $x^2$ term does not depend on $y$, so it adds nothing to the divergence.

### PYQ

1. 10 Mar 2022 Group C Q6 (4). $\mathbf{D}=10 r^2\mathbf{a}_r\ \mathrm{mC/m}^2$ inside $r\le 40\,\mathrm{cm}$, $0\le\theta\le\pi/4$, full $\phi$. Total charge.

**Answer:** $\nabla\cdot\mathbf{D}=40 r\ \mathrm{mC/m}^3$. Integrating over that cone gives $0.471\,\mathrm{mC}$. The full ball, $\theta$ to $\pi$, would be $3.22\,\mathrm{mC}$. Use the printed $\theta$.

2. Group C Q9 (4). $\rho_v=60\rho\ \mathrm{C/m}^3$ for $\rho<1\,\mathrm{m}$, zero outside. Find $D_\rho$ everywhere. A surface charge is then placed on $\rho=2$ so that $D_\rho$ just outside is twice $D_\rho$ just inside.

**Answer:** Gaussian cylinder: $\mathbf{D}=20\rho^2\mathbf{a}_\rho$ inside and $(20/\rho)\mathbf{a}_\rho$ outside. At $\rho=2$, $D_\rho=10$. The sheet must satisfy $D_\mathrm{out}-D_\mathrm{in}=\rho_S$, so $\rho_S=10\ \mathrm{C/m}^2$.

---

## 13. Potential and $\mathbf{E}=-\nabla V$

![[sem3/04-emft/notes/figures/vc-potential-path.svg]]

$$
V_{AB}=V_A-V_B=-\int_B^A\mathbf{E}\cdot d\mathbf{l},\qquad
\mathbf{E}=-\nabla V.
$$

Point charge, $V(\infty)=0$:

$$
V=\frac{Q}{4\pi\varepsilon_0 r}.
$$

Potential is a scalar. Superpose numbers, not arrows.

Work done **by an external agent** moving $Q$ slowly from $A$ to $B$ (Sadiku, and the convention used in this course):

$$
W=Q(V_B-V_A)=-Q\int_A^B\mathbf{E}\cdot d\mathbf{l}.
$$

If $\nabla\times\mathbf{E}=\mathbf{0}$, every path gives the same $V$ and the same $W$. Change one coordinate at a time: $r$, then $\theta$, then $\phi$. If the curl is not zero, say so and integrate the path that was asked. The field of the 9 Sep 2026 mid is the second kind: do not replace it by $Q\Delta V$.

### Worked — Sadiku Example 4.10

$-4\,\mu\mathrm{C}$ at $(2,-1,3)$, $5\,\mu\mathrm{C}$ at $(0,4,-2)$, potential at $(1,0,1)$, zero at infinity.

$$
R_1=\sqrt{6},\quad R_2=\sqrt{26},
$$

$$
V=9\times 10^9\left(\frac{-4\times 10^{-6}}{\sqrt{6}}+\frac{5\times 10^{-6}}{\sqrt{26}}\right)
=9\times 10^3(-1.633+0.9806)=-5.872\,\mathrm{kV}.
$$

### Worked — Sadiku Example 4.12

$V=(10/r^2)\sin\theta\cos\phi$.

(a) At $(2,\pi/2,0)$:

$$
\mathbf{E}=-\nabla V=\frac{20}{r^3}\sin\theta\cos\phi\,\mathbf{a}_r
-\frac{10}{r^3}\cos\theta\cos\phi\,\mathbf{a}_\theta
+\frac{10}{r^3}\sin\phi\,\mathbf{a}_\phi.
$$

$$
\mathbf{E}(2,\pi/2,0)=2.5\mathbf{a}_r,\qquad
\mathbf{D}=2.5\varepsilon_0\mathbf{a}_r=22.1\mathbf{a}_r\,\mathrm{pC/m}^2.
$$

(b) Move $10\,\mu\mathrm{C}$ from $A(1,30^\circ,120^\circ)$ to $B(4,90^\circ,60^\circ)$. Curl of a gradient is zero, so

$$
V_A=10\cdot\sin 30^\circ\cdot\cos 120^\circ=-2.5\,\mathrm{V},
$$

$$
V_B=\frac{10}{16}\cdot 1\cdot\frac12=0.3125\,\mathrm{V},
$$

$$
W=10\times 10^{-6}(0.3125+2.5)=28.125\,\mu\mathrm{J}.
$$

The long way, one coordinate at a time, gives $\int_A^B\mathbf{E}\cdot d\mathbf{l}=-2.8125$ and $W=-Q$ times that integral. Same number. This is the path style of the September 2026 Q3.

### Practice

1. Sadiku Problem 4.28. $V=xy^2z$. Energy expended by the external agent moving $2\,\mu\mathrm{C}$ from $(1,-1,2)$ to $(2,1,-3)$.

**Answer:** $V_A=2$, $V_B=-6$, $W=2\times 10^{-6}(-8)=-16\,\mu\mathrm{J}$.

2. Sadiku Problem 4.31(a). $V=x^2 y(z+3)$. Find $\mathbf{E}$ at $(3,4,-6)$.

**Answer:** $\mathbf{E}=-\nabla V=-(2xy(z+3),\,x^2(z+3),\,x^2 y)=(72,\,27,\,-36)\,\mathrm{V/m}$.

### PYQ

1. 28 Feb 2023 Q4 (6). $\mathbf{E}=-8xy\mathbf{a}_x-4x^2\mathbf{a}_y+\mathbf{a}_z\ \mathrm{V/m}$. Work to carry $6\,\mathrm{C}$ from $A(1,8,5)$ to $B(2,18,6)$ along $y=3x^2+z$, $z=x+4$, and by the shortest path.

**Answer:** $\nabla\times\mathbf{E}=\mathbf{0}$, so the path does not matter. $V=4x^2 y-z$, $V_A=27$, $V_B=282$, $W=6\times 255=1530\,\mathrm{J}$. Write that the two paths agree.

2. 9 Sep 2026 Q3 (6). Move $10\,\mu\mathrm{C}$ from the origin to $(1,\pi/4,\pi/2)$ in

$$
\mathbf{E}=5r\mathbf{a}_r+\frac{10}{r\sin\theta}\mathbf{a}_\phi\ \mathrm{V/m}
$$

along origin $\to(1,\pi/2,0)\to(1,\pi/2,\pi/2)\to(1,\pi/4,\pi/2)$. Confirm the endpoints on the photo.

**Answer:** Radial leg $\int_0^1 5r\,dr=5/2$. The $\phi$ leg gives $\int 10\,d\phi=5\pi$. The $\theta$ leg has $E_\theta=0$. External work $W=-Q\int\mathbf{E}\cdot d\mathbf{l}=-1.821\times 10^{-4}\,\mathrm{J}$. Curl is zero off the $z$-axis, but $E_\phi$ is singular on that axis and a $\phi$ loop around it is not zero, so do not swap in a different path.

3. Group C Q7 (4). $\mathbf{E}=5e^{-2x}(\sin 2y\,\mathbf{a}_x-\cos 2y\,\mathbf{a}_y)$. Streamline through $P(0.5,\pi/10,0)$, and a unit tangent there.

**Answer:** $\dfrac{dy}{dx}=-\cot 2y$ integrates to $\tfrac12\ln(\cos 2y)-x=\tfrac12\ln(\cos\pi/5)-0.5$. Unit tangent at $P$ is $\sin(\pi/5)\mathbf{a}_x-\cos(\pi/5)\mathbf{a}_y$.

---

## 14. Dipole

![[sem3/04-emft/notes/figures/vc-dipole.svg]]

$\mathbf{p}=Q\mathbf{d}$, with $\mathbf{d}$ from the negative charge to the positive charge.

Far from the dipole ($R\gg d$):

$$
V=\frac{\mathbf{p}\cdot\mathbf{a}_R}{4\pi\varepsilon_0 R^2}=\frac{\mathbf{p}\cdot\mathbf{R}}{4\pi\varepsilon_0 R^3},
$$

$$
\mathbf{E}=\frac{1}{4\pi\varepsilon_0 R^3}\bigl(2p\cos\theta\,\mathbf{a}_r+p\sin\theta\,\mathbf{a}_\theta\bigr).
$$

$\mathbf{R}$ runs from the dipole to the field point. $\theta$ is the angle from $\mathbf{p}$ to $\mathbf{R}$. On the axis, $\theta=0$ and $\mathbf{E}$ is along $\mathbf{p}$. In the equatorial plane, $\theta=90^\circ$ and $\mathbf{E}$ is opposite $\mathbf{p}$.

### Worked — Sadiku Example 4.13

$\mathbf{p}_1=-5\mathbf{a}_z\,\mathrm{nC\cdot m}$ at $(0,0,-2)$, $\mathbf{p}_2=9\mathbf{a}_z\,\mathrm{nC\cdot m}$ at $(0,0,3)$. Potential at the origin.

$$
\mathbf{R}_1=2\mathbf{a}_z,\quad \mathbf{p}_1\cdot\mathbf{R}_1=-10\times 10^{-9},\quad R_1^3=8,
$$

$$
\mathbf{R}_2=-3\mathbf{a}_z,\quad \mathbf{p}_2\cdot\mathbf{R}_2=-27\times 10^{-9},\quad R_2^3=27.
$$

$$
V=9\times 10^9\left(\frac{-10}{8}-\frac{27}{27}\right)10^{-9}=9(-2.25)=-20.25\,\mathrm{V}.
$$

### Worked — Sadiku Practice 4.13

$\mathbf{p}=100\mathbf{a}_z\,\mathrm{pC\cdot m}$ at the origin.

(a) $(0,0,10)$ is on the axis, $R=10$, $\theta=0$.

$$
V=\frac{9\times 10^9\cdot 100\times 10^{-12}}{100}=9\,\mathrm{mV},
$$

$$
\mathbf{E}=\frac{2\cdot 9\times 10^9\cdot 100\times 10^{-12}}{10^3}\mathbf{a}_z=1.8\mathbf{a}_z\,\mathrm{mV/m}.
$$

(b) $(1,\pi/3,\pi/2)$: $R=1$, $\theta=60^\circ$.

$$
V=9\times 10^9\cdot 100\times 10^{-12}\cdot\cos 60^\circ=0.45\,\mathrm{V},
$$

$$
\mathbf{E}=0.9\mathbf{a}_r+0.779\mathbf{a}_\theta\ \mathrm{V/m}.
$$

### Practice

1. Dipole $\mathbf{p}=p\mathbf{a}_z$ at the origin. Find $V$ and $\mathbf{E}$ at $(0,0,-R)$, with $R>0$.

**Answer:** $\theta=180^\circ$, $\cos\theta=-1$. $V=-p/(4\pi\varepsilon_0 R^2)$. $\mathbf{E}=(-2p/(4\pi\varepsilon_0 R^3))\mathbf{a}_r$. Since $\mathbf{a}_r=-\mathbf{a}_z$ there, $\mathbf{E}$ still points along $+\mathbf{a}_z$, the same direction as on the $+z$ axis.

2. Two charges $+Q$ and $-Q$ are $d$ apart. How does $|\mathbf{p}|$ compare with the far-field formula’s assumption?

**Answer:** $|\mathbf{p}|=Qd$. The $1/R^2$ potential and the $1/R^3$ field are the far-field forms, used when $R\gg d$.

### PYQ — 28 Feb 2023 Q6 (2)

$\mathbf{p}=3\mathbf{a}_x-5\mathbf{a}_y+10\mathbf{a}_z\ \mathrm{nC\cdot m}$ at $(1,2,-4)$. Potential at $(2,3,4)$.

**Answer:** $\mathbf{R}=(1,1,8)$, $\mathbf{p}\cdot\mathbf{R}=78\times 10^{-9}$, $R=\sqrt{66}$.

$$
V=9\times 10^9\frac{78\times 10^{-9}}{66^{3/2}}=1.31\,\mathrm{V}.
$$

---

## 15. Energy

![[sem3/04-emft/notes/figures/vc-energy.svg]]

Assembling point charges one at a time, each brought in from infinity:

$$
W=\frac12\sum_i Q_i V_i=\frac{1}{4\pi\varepsilon_0}\sum_{i<j}\frac{Q_i Q_j}{R_{ij}}.
$$

The factor $\tfrac12$ is already built in if you use the assembly story: charge $1$ costs nothing, charge $2$ feels only charge $1$, charge $3$ feels $1$ and $2$. The $\tfrac12\sum Q_i V_i$ form counts every pair twice and then halves.

Stored in the field:

$$
W_E=\frac12\int\rho_v V\,dv=\frac12\int\mathbf{D}\cdot\mathbf{E}\,dv=\frac{\varepsilon}{2}\int E^2\,dv.
$$

Field of a uniformly charged sphere of total $Q$ and radius $a$, integrated for $r>a$ only (the outside contribution, also the energy outside a conducting sphere of radius $a$):

$$
W_E=\frac{Q^2}{8\pi\varepsilon_0 a}.
$$

Between two radii $a<r<b$ around a total charge $Q$:

$$
W_E=\frac{Q^2}{8\pi\varepsilon_0}\left(\frac{1}{a}-\frac{1}{b}\right).
$$

### Worked — Sadiku Example 4.14

$-1\,\mathrm{nC}$ at the origin, $4\,\mathrm{nC}$ at $(0,0,1)$, $3\,\mathrm{nC}$ at $(1,0,0)$.

Bring them in that order. First charge: $0$. Second feels the first across $1\,\mathrm{m}$:

$$
W_2=9\times 10^9\frac{(4\times 10^{-9})(-1\times 10^{-9})}{1}=-36\,\mathrm{nJ}.
$$

Third feels both. Distance to the first is $1$, to the second is $\sqrt{2}$:

$$
W_3=9\times 10^9\cdot 3\times 10^{-9}\left(\frac{-10^{-9}}{1}+\frac{4\times 10^{-9}}{\sqrt{2}}\right)
=27\left(-1+\frac{4}{\sqrt{2}}\right)\mathrm{nJ}=49.37\,\mathrm{nJ}.
$$

$$
W=-36+49.37=13.37\,\mathrm{nJ}.
$$

The pair sum $\tfrac{1}{4\pi\varepsilon_0}(Q_1Q_2+Q_1Q_3+Q_2Q_3/R_{23})$ is the same $9(12/\sqrt{2}-7)\,\mathrm{nJ}$.

### Worked — Sadiku Example 4.15

Uniform ball $\rho_v=\rho_0$ for $r\le R$, zero outside. $Q=4\pi R^3\rho_0/3$.

$$
\mathbf{E}=\frac{\rho_0 R^3}{3\varepsilon_0 r^2}\mathbf{a}_r\ (r\ge R),
\qquad
\mathbf{E}=\frac{\rho_0 r}{3\varepsilon_0}\mathbf{a}_r\ (r\le R).
$$

$V(\infty)=0$ fixes the outside potential by integrating inward:

$$
V(r\ge R)=\frac{\rho_0 R^3}{3\varepsilon_0 r}.
$$

Inside, integrate $\mathbf{E}$ and match $V(R)$:

$$
V(r\le R)=\frac{\rho_0}{6\varepsilon_0}(3R^2-r^2).
$$

Energy stored inside the ball:

$$
W=\frac{\varepsilon_0}{2}\int_0^R\left(\frac{\rho_0 r}{3\varepsilon_0}\right)^2 4\pi r^2\,dr
=\frac{2\pi\rho_0^2 R^5}{45\varepsilon_0}.
$$

### Practice

1. Sadiku Practice 4.14. Place, in order, $1\,\mathrm{nC}$ at the origin, $-2\,\mathrm{nC}$ at $(1,0,0)$, $3\,\mathrm{nC}$ at $(0,0,-1)$, $-4\,\mathrm{nC}$ at $(0,0,1)$. Energy after each arrival.

**Answer:** $0$, $-18\,\mathrm{nJ}$, $-29.18\,\mathrm{nJ}$, $-68.27\,\mathrm{nJ}$.

2. Energy outside a conducting sphere of radius $a$ carrying $Q$, in free space.

**Answer:** $\mathbf{E}=Q/(4\pi\varepsilon_0 r^2)\,\mathbf{a}_r$ for $r>a$ and $0$ inside the conductor.

$$
W=\frac{\varepsilon_0}{2}\int_a^\infty E^2\,4\pi r^2\,dr=\frac{Q^2}{8\pi\varepsilon_0 a}.
$$

### PYQ — 28 Feb 2023 Q5 (4)

A sphere $r=4\,\mathrm{cm}$ in free space carries $\rho_S=20\,\mu\mathrm{C/m}^2$. The shell $6\,\mathrm{cm}<r<r_A$ stores $1\,\mathrm{mJ}$. Find $r_A$.

**Answer:** $Q=4\pi(0.04)^2(20\times 10^{-6})=4.021\times 10^{-7}\,\mathrm{C}$.

$$
\frac{Q^2}{8\pi\varepsilon_0}\left(\frac{1}{0.06}-\frac{1}{r_A}\right)=10^{-3}
\implies r_A=6.54\,\mathrm{cm}.
$$

---

## What the paper keeps asking

Do these in this order. They are the moves in the 2022 groups and the 28 Feb 2023 and 9 Sep 2026 mids.

1. Unit vector, projection, angle. Section 1.
2. Convert the given point and the given vector. Watch the quadrant. Section 3.
3. Write $d\mathbf{l}$ or $d\mathbf{S}$ before integrating. Sections 4 and 5.
4. Closed surface: try $\int(\nabla\cdot\mathbf{D})\,dv$ if symmetry is missing. Section 7 and Example 4.8.
5. Gauss only after naming the surface. Section 12.
6. Test $\nabla\times\mathbf{E}$ before writing $W=Q\Delta V$. Section 13.
7. Dipole $\mathbf{R}$ points from the dipole to the point. Energy uses the assembly order or the $\tfrac12$. Sections 14 and 15.
