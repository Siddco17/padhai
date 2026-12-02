---
tags: [course/emft, endsem]
---

# Group 1 — questions you can do

These match a method you have already used. Each question is written out, then solved in order.

May 2025 in this sheet: **Q3a only** (5 marks). The rest of that paper is on the group-2 formula sheet, or in the skip list there.

## May 2023 — current element

A current element

$$
I\,d\mathbf{l}=10^{-3}(2\mathbf{a}_x+4\mathbf{a}_y-\mathbf{a}_z)\ \mathrm{A\cdot m}
$$

sits at $A(-5,3,-2)$ and produces $d\mathbf{H}$ at $B(3,-4,3)$.

(a) Unit vector along $d\mathbf{H}$ at $B$. (b) $|d\mathbf{H}|$ at $B$. (c) Direction of $I\,d\mathbf{l}$ so that $d\mathbf{H}=\mathbf{0}$ at $B$.

**1.** $\mathbf{R}$ goes from the element to the point.

$$
\mathbf{R}=(3-(-5))\mathbf{a}_x+(-4-3)\mathbf{a}_y+(3-(-2))\mathbf{a}_z
=8\mathbf{a}_x-7\mathbf{a}_y+5\mathbf{a}_z.
$$

$$
R=\sqrt{64+49+25}=\sqrt{138}=11.75\,\mathrm{m}.
$$

**2.** Cross the element’s direction with $\mathbf{R}$. Leave the $10^{-3}$ for the end.

$$
(2,4,-1)\times(8,-7,5)=(13,-18,-46).
$$

**3.** Length of that cross product: $\sqrt{169+324+2116}=\sqrt{2609}=51.08$.

(a) Divide by $51.08$:

$$
0.255\,\mathbf{a}_x-0.352\,\mathbf{a}_y-0.901\,\mathbf{a}_z.
$$

(b) Put the $10^{-3}$ and the $4\pi R^3$ back.

$$
|d\mathbf{H}|=\frac{10^{-3}\times 51.08}{4\pi(11.75)^3}=2.51\times 10^{-6}\,\mathrm{A/m}.
$$

(c) The cross product is zero when the element is parallel to $\mathbf{R}$, so along $8\mathbf{a}_x-7\mathbf{a}_y+5\mathbf{a}_z$.

## May 2023 — lossless wave

$\sigma=0$, $\mu_r=1$,

$$
\mathbf{E}=800\sin(10^6 t-0.01z)\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

Find $\varepsilon_r$ and $\mathbf{H}$.

**1.** $\omega=10^6$, $\beta=0.01$. The minus sign means travel in $+z$.

**2.** $v=\omega/\beta=10^8\,\mathrm{m/s}$.

**3.** $v=c/\sqrt{\varepsilon_r}$, so $\sqrt{\varepsilon_r}=3$ and $\varepsilon_r=9$.

**4.** $\eta=120\pi/3=125.7\,\Omega$. Then $800/125.7=6.366$.

**5.** $\mathbf{E}$ is along $y$, so $\mathbf{H}$ is along $-x$.

$$
\mathbf{H}=-6.366\sin(10^6 t-0.01z)\,\mathbf{a}_x\quad\mathrm{A/m}.
$$

## May 2023 — two dielectrics

Two dielectrics meet on $z=0$. For $z>0$, $\varepsilon_r=4$. For $z<0$, $\varepsilon_r=3$. For $z\ge 0$,

$$
\mathbf{E}=5\mathbf{a}_x-2\mathbf{a}_y+3\mathbf{a}_z\quad\mathrm{kV/m}.
$$

Find $\mathbf{E}$ below the plane, and the angles both fields make with the interface.

**1.** $x$ and $y$ are tangential. Copy them: $5$ and $-2$.

**2.** Normal $D$ matches. $\varepsilon_r E_z$ is the normal piece, and $\varepsilon_0$ cancels.

$$
4\times 3=3\,E_{z2},\qquad E_{z2}=4.
$$

$$
\mathbf{E}_2=5\mathbf{a}_x-2\mathbf{a}_y+4\mathbf{a}_z\quad\mathrm{kV/m}.
$$

**3.** Angle with the interface: $\sin\alpha=|E_z|/|\mathbf{E}|$.

$$
|\mathbf{E}_1|=\sqrt{25+4+9}=\sqrt{38},\quad\alpha_1=\sin^{-1}(3/\sqrt{38})=29.1^\circ.
$$

$$
|\mathbf{E}_2|=\sqrt{25+4+16}=\sqrt{45},\quad\alpha_2=\sin^{-1}(4/\sqrt{45})=36.6^\circ.
$$

## Summer 2024 Q1(i) — force on one element

$$
\mathbf{B}=2\mathbf{a}_x+6\mathbf{a}_y\ \mathrm{Wb/m^2},
$$

with a current element $0.3\,\mathbf{a}_x$ in mA·m. Find the force.

$\mathrm{Wb/m^2}$ is tesla. $I\,d\mathbf{l}=0.3\times 10^{-3}\,\mathbf{a}_x$.

$$
\mathbf{a}_x\times(2\mathbf{a}_x+6\mathbf{a}_y)=6\mathbf{a}_z.
$$

$$
d\mathbf{F}=1.8\times 10^{-3}\,\mathbf{a}_z\ \mathrm{N}.
$$

## Summer 2024 Q1(ii) — given flux

A coil has $\phi=10t^2+5t+6\,\mathrm{mWb}$. Find the induced emf at $t=15\,\mathrm{s}$.

$$
v=-\frac{d\phi}{dt}=-(20t+5)\,\mathrm{mV}.
$$

At $t=15$, $v=-305\,\mathrm{mV}$. The constant $6$ dies. The minus sign stays.

## Summer 2024 Q2b — free-space wave

$$
\mathbf{E}=20\sin(10^8 t-\beta z)\,\mathbf{a}_y\quad\mathrm{V/m},
$$

with $\sigma=0$, $\mu=\mu_0$, $\varepsilon=\varepsilon_0$. Find $\beta$ and $\mathbf{H}$.

$$
\beta=\frac{10^8}{3\times 10^8}=\frac13\,\mathrm{rad/m},\qquad
\frac{20}{120\pi}=\frac{1}{6\pi}.
$$

$$
\mathbf{H}=-\frac{1}{6\pi}\sin\left(10^8 t-\frac{z}{3}\right)\mathbf{a}_x\quad\mathrm{A/m}.
$$

## Summer 2024 Q5b — cube

$$
\mathbf{G}=(16xy-z)\,\mathbf{a}_x+8z^3\,\mathbf{a}_y-x\,\mathbf{a}_z.
$$

(i) Is $\mathbf{G}$ conservative? (ii) Net flux out of the cube $0<x,y,z<1$. (iii) Circulation around $z=0$, $0<x<1$, $0<y<1$, anticlockwise.

**1.** A field is conservative only when its curl is zero. Here

$$
(\nabla\times\mathbf{G})_z=\frac{\partial G_y}{\partial x}-\frac{\partial G_x}{\partial y}=-16x,
$$

which is not zero, so $\mathbf{G}$ is not conservative.

**2.** Closed flux is the volume integral of the divergence.

$$
\nabla\cdot\mathbf{G}=\frac{\partial}{\partial x}(16xy-z)=16y.
$$

$$
\int_0^1\int_0^1\int_0^1 16y\,dx\,dy\,dz=8.
$$

**3.** Circulation on that square is the flux of the curl through it.

$$
\int_0^1\int_0^1(-16x)\,dx\,dy=-8.
$$

## May 2025 Q3a — free-space wave

In a medium with $\sigma=0$, $\mu=\mu_0$ and $\varepsilon=\varepsilon_0$,

$$
\mathbf{E}=20\sin(10^8 t-\beta z)\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

Find the phase constant and $\mathbf{H}$.

**1.** Free space, so the crest moves at $c$ and $\eta=120\pi$.

**2.** The number on $t$ is $\omega=10^8$.

$$
\beta=\frac{\omega}{c}=\frac{10^8}{3\times 10^8}=\frac13\,\mathrm{rad/m}.
$$

**3.** The peak of $\mathbf{H}$ is the peak of $\mathbf{E}$ divided by $\eta$.

$$
\frac{20}{120\pi}=\frac{1}{6\pi}.
$$

**4.** Travel is $+z$ because the bracket is $\omega t-\beta z$. $\mathbf{E}$ is along $y$, so $\mathbf{a}_y\times(-\mathbf{a}_x)=\mathbf{a}_z$ and $\mathbf{H}$ is along $-x$.

$$
\mathbf{H}=-\frac{1}{6\pi}\sin\left(10^8 t-\frac{z}{3}\right)\mathbf{a}_x\quad\mathrm{A/m}.
$$

## May 2026 Q1C — wedge

$$
\mathbf{A}=\rho\cos\phi\,\mathbf{a}_\rho+z\sin\phi\,\mathbf{a}_z.
$$

Circulation around $0\le\rho\le 2$, $0\le\phi\le 60^\circ$, $z=0$.

On $z=0$, $(\nabla\times\mathbf{A})_z=\sin\phi$. Multiply by $\rho\,d\rho\,d\phi$ and separate the integrals.

$$
\left(\int_0^2\rho\,d\rho\right)\left(\int_0^{\pi/3}\sin\phi\,d\phi\right)=2\times\frac12=1.
$$

## May 2026 Q4B — $\mathbf{E}$ across $z=0$

$z=0$ separates $\varepsilon_{r1}=2$ and $\varepsilon_{r2}=3$. In region 1,

$$
\mathbf{E}_1=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+(5+z)\,\mathbf{a}_z.
$$

Find $\mathbf{E}_2$ and $\mathbf{D}_2$.

**1.** The rules apply on the plane. Put $z=0$:

$$
\mathbf{E}_1=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+5\mathbf{a}_z.
$$

**2.** Copy $E_x$ and $E_y$. Match normal $D$:

$$
2\times 5=3\,E_{z2},\qquad E_{z2}=\frac{10}{3}.
$$

$$
\mathbf{E}_2=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+\frac{10}{3}\mathbf{a}_z.
$$

**3.** $\mathbf{D}_2=3\varepsilon_0\mathbf{E}_2$, so the normal piece is $10\varepsilon_0$, the same as $\mathbf{D}_1$’s normal piece.

$$
\mathbf{D}_2=6\varepsilon_0 y\,\mathbf{a}_x-9\varepsilon_0 x\,\mathbf{a}_y+10\varepsilon_0\,\mathbf{a}_z.
$$

## May 2026 Q4C — $\mathbf{H}$ across the same plane

Same $\varepsilon_r$ values. In region 1,

$$
\mathbf{H}_1=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+(5+z)\,\mathbf{a}_z.
$$

Find $\mathbf{H}_2$ and $\mathbf{B}_2$.

No $\mu_r$ is printed, so $\mu=\mu_0$ on both sides. Tangential $H$ is copied. Normal $B$ is copied, and equal $\mu$ means normal $H$ is copied too. Do not multiply $H_z$ by $2/3$. That factor was for $E_z$, because $\varepsilon$ changed.

At $z=0$,

$$
\mathbf{H}_2=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+5\mathbf{a}_z,\qquad
\mathbf{B}_2=\mu_0\mathbf{H}_2.
$$
