---
tags: [course/emft, endsem]
---

# Block 3 — Electrostatics

About 28 marks on the three full-syllabus papers, and almost the whole of every mid: Feb 2023 (30), Sep 2026 (30), Feb 2024 (the numerical half). The repeated jobs are Gauss on a sphere, line, or sheet; potential of a line, an arc, and a sector; work in a given $\mathbf{E}$; a dipole; energy outside a shell; a ring on its axis.

[[sem3/04-emft/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/04-emft/notes/endsem-blocks/02-magnetostatics|magnetostatics]] · next [[sem3/04-emft/notes/endsem-blocks/04-faraday-displacement|Faraday]].

## Summary

Point charges add as vectors for $\mathbf{E}$ and as numbers for $V$. Gauss finds $\mathbf{D}$ only when symmetry makes $\mathbf{D}$ constant on the surface and perpendicular to it. A ring, a finite line, and a disc are Coulomb integrals: write $dQ$, keep the component symmetry does not kill, integrate. Work in a static field is $Q$ times the change in $V$, after you have checked that $\nabla\times\mathbf{E}=\mathbf{0}$. If the curl is not zero, integrate the path they named.

## Formulas

$$
\mathbf{E}=\frac{Q}{4\pi\varepsilon_0 r^2}\mathbf{a}_r,\qquad
V=\frac{Q}{4\pi\varepsilon_0 r}
$$

with $V(\infty)=0$, and $1/(4\pi\varepsilon_0)=9\times 10^9$.

Gauss, free charge:

$$
\oint\mathbf{D}\cdot d\mathbf{S}=Q_{\mathrm{enc}},\qquad\nabla\cdot\mathbf{D}=\rho_v,\qquad\mathbf{E}=\mathbf{D}/\varepsilon
$$

| Source | $\mathbf{D}$ |
|---|---|
| Point, or outside a ball of total charge $Q$ | $Q/(4\pi r^2)\,\mathbf{a}_r$ |
| Uniform ball, density $\rho_v$, inside | $\rho_v r/3\,\mathbf{a}_r$ |
| Infinite line, $\rho_L$ | $\rho_L/(2\pi\rho)\,\mathbf{a}_\rho$ |
| Infinite sheet, $\rho_S$ | $\rho_S/2$ on each side |

Outside a uniform sphere the field is the point-charge field of the total charge. Inside, it grows linearly with $r$.

Potential from a distribution, zero at infinity:

$$
V=\frac{1}{4\pi\varepsilon_0}\int\frac{dq}{R}
$$

- On the axis of a ring, $R$ is the same for every element, so $V=Q/(4\pi\varepsilon_0 R)$ and the surviving field is the axial piece $Q\cos\alpha/(4\pi\varepsilon_0 R^2)$.
- A finite line in the $z=0$ plane, field point on the $z$-axis: $R=\sqrt{y^2+z_P^2}$ and the integral is a logarithm.
- A circular sector of surface charge, same point: $\int\rho\,d\rho/\sqrt{\rho^2+z_P^2}=\sqrt{\rho^2+z_P^2}$.

Work by an external agent, static field, $\nabla\times\mathbf{E}=\mathbf{0}$:

$$
W=Q(V_B-V_A)=-Q\int_A^B\mathbf{E}\cdot d\mathbf{l}
$$

Dipole $\mathbf{p}=Q\mathbf{d}$, from the negative charge to the positive, located at the given point. $\mathbf{R}$ runs from the dipole to the field point.

$$
V=\frac{\mathbf{p}\cdot\mathbf{R}}{4\pi\varepsilon_0 R^3}
$$

Energy in a volume where you already know $\mathbf{E}$:

$$
W_E=\frac{\varepsilon}{2}\int E^2\,dv
$$

Uniform ball of radius $b$, total charge $Q$, all space:

$$
W=\frac{3}{5}\frac{Q^2}{4\pi\varepsilon_0 b}=\frac{4\pi\rho_v^2 b^5}{15\varepsilon}
$$

Energy stored outside a spherical shell of total charge $Q$, between $r_1$ and $r_A$:

$$
W=\frac{Q^2}{8\pi\varepsilon_0}\left(\frac{1}{r_1}-\frac{1}{r_A}\right)
$$

Coaxial capacitor, length $L$, inner radius $a$, outer radius $b$, dielectric $\varepsilon$:

$$
C=\frac{2\pi\varepsilon L}{\ln(b/a)}
$$

$\mathbf{E}=-\nabla V$. Cartesian, cylindrical, spherical:

$$
\nabla V=\frac{\partial V}{\partial x}\mathbf{a}_x+\frac{\partial V}{\partial y}\mathbf{a}_y+\frac{\partial V}{\partial z}\mathbf{a}_z
$$

$$
\nabla V=\frac{\partial V}{\partial\rho}\mathbf{a}_\rho+\frac{1}{\rho}\frac{\partial V}{\partial\phi}\mathbf{a}_\phi+\frac{\partial V}{\partial z}\mathbf{a}_z
$$

$$
\nabla V=\frac{\partial V}{\partial r}\mathbf{a}_r+\frac{1}{r}\frac{\partial V}{\partial\theta}\mathbf{a}_\theta+\frac{1}{r\sin\theta}\frac{\partial V}{\partial\phi}\mathbf{a}_\phi
$$

Three $+Q$ at the corners of an equilateral triangle are in equilibrium when the charge at the centre is

$$
q=-\frac{Q}{\sqrt{3}}
$$

The centre-to-vertex distance is $a/\sqrt{3}$. The two neighbours push a corner charge with resultant $\sqrt{3}\,kQ^2/a^2$. The centre charge cancels that resultant.

## Solved PYQs

### February 2023 Q1 — line, arc, sector at $P(0,0,5)$ (6 marks)

All three lie in $z=0$. The line $\rho_{LA}=\pi\,\mathrm{nC/m}$ runs from $(0,4,0)$ to $(0,6,0)$. The arc has radius $4\,\mathrm{m}$, $\rho_{LB}=1.5\,\mathrm{nC/m}$, opening $20^\circ=\pi/9$. The sector has $\rho_{SC}=1\,\mathrm{nC/m^2}$, $\rho$ from $2$ to $4$, same $20^\circ$.

**(a)** Charges.

$$
Q_A=\pi\times 2=6.28\,\mathrm{nC},
$$

$$
Q_B=1.5\times 10^{-9}\times 4\times\frac{\pi}{9}=2.09\,\mathrm{nC},
$$

$$
Q_C=10^{-9}\times\frac12(16-4)\times\frac{\pi}{9}=2.09\,\mathrm{nC}.
$$

**(b)** Potentials, $9\times 10^9$ and the nano already folded in.

Line, $R=\sqrt{y^2+25}$:

$$
V_A=9\pi\ln\frac{6+\sqrt{61}}{4+\sqrt{41}}=8.01\,\mathrm{V}.
$$

Arc, every point is $\sqrt{41}$ from $P$:

$$
V_B=\frac{9\times 10^9\times 2.09\times 10^{-9}}{\sqrt{41}}=2.94\,\mathrm{V}.
$$

Sector:

$$
\int_2^4\frac{\rho\,d\rho}{\sqrt{\rho^2+25}}=\sqrt{41}-\sqrt{29},
$$

$$
V_C=9\times\frac{\pi}{9}\times(\sqrt{41}-\sqrt{29})=3.20\,\mathrm{V}.
$$

**(c)** $V_P=8.01+2.94+3.20=14.15\,\mathrm{V}$. Potentials add as numbers.

### February 2023 Q4 — work, both paths (6 marks)

$$
\mathbf{E}=-8xy\,\mathbf{a}_x-4x^2\,\mathbf{a}_y+\mathbf{a}_z\quad\mathrm{V/m}.
$$

Move $6\,\mathrm{C}$ from $A(1,8,5)$ to $B(2,18,6)$.

Curl first. $\partial E_y/\partial x-\partial E_x/\partial y=-8x-(-8x)=0$, and the other two components are zero. The field is conservative, so the given path $y=3x^2+z$, $z=x+4$ and the straight path are the same work.

$$
\mathbf{E}=-\nabla V\quad\Rightarrow\quad V=4x^2 y-z.
$$

$$
V_A=4\cdot 1\cdot 8-5=27,\qquad V_B=4\cdot 4\cdot 18-6=282.
$$

$$
W=6(282-27)=1530\,\mathrm{J}
$$

on both paths. That last sentence is the comment they asked for.

### February 2023 Q6 — dipole (2 marks)

$\mathbf{p}=3\mathbf{a}_x-5\mathbf{a}_y+10\mathbf{a}_z$ nC·m at $Q(1,2,-4)$. Field point $P(2,3,4)$.

$$
\mathbf{R}=\mathbf{a}_x+\mathbf{a}_y+8\mathbf{a}_z,\qquad R=\sqrt{66}=8.124\,\mathrm{m},
$$

$$
\mathbf{p}\cdot\mathbf{R}=78\times 10^{-9}.
$$

$$
V=\frac{9\times 10^9\times 78\times 10^{-9}}{(\sqrt{66})^3}=1.309\,\mathrm{V}.
$$

### February 2023 Q5 — energy outside a shell (4 marks)

Surface $r=4\,\mathrm{cm}$, $\rho_S=20\,\mu\mathrm{C/m^2}$. The region $6\,\mathrm{cm}<r<r_A$ stores $1\,\mathrm{mJ}$. Find $r_A$.

$$
Q=4\pi(0.04)^2(20\times 10^{-6})=4.021\times 10^{-7}\,\mathrm{C}.
$$

Outside the shell the field is the point-charge field. The integral of $(\varepsilon_0/2)E^2$ between two radii collapses to

$$
W=\frac{Q^2}{8\pi\varepsilon_0}\left(\frac{1}{0.06}-\frac{1}{r_A}\right)=10^{-3}.
$$

$$
\frac{Q^2}{8\pi\varepsilon_0}=7.277\times 10^{-4},
\qquad
r_A=6.54\,\mathrm{cm}.
$$

### May 2023 Q10 — cylindrical $\mathbf{D}$, charge, flux (5 marks)

$$
\mathbf{D}=2\rho(z+1)\cos\phi\,\mathbf{a}_\rho-\rho(z+1)\sin\phi\,\mathbf{a}_\phi+\rho^2\cos\phi\,\mathbf{a}_z
\quad\mu\mathrm{C/m^2}.
$$

Cylindrical divergence:

$$
\rho_v=3(z+1)\cos\phi\quad\mu\mathrm{C/m^3}.
$$

Volume $0<\rho<2$, $0<\phi<\pi/2$, $0<z<4$:

$$
\int_0^2\rho\,d\rho=2,\quad
\int_0^{\pi/2}\cos\phi\,d\phi=1,\quad
\int_0^4 3(z+1)\,dz=36,
$$

$$
Q=72\,\mu\mathrm{C}.
$$

Outward flux, face by face. On $\rho=2$, $D_\rho\,dS_\rho$ integrates to $96\,\mu\mathrm{C}$. On $\phi=\pi/2$, $D_\phi=-\rho(z+1)$ and the outward element is $+d\rho\,dz$, which integrates to $-24\,\mu\mathrm{C}$. On $z=4$, $D_z=\rho^2\cos\phi$ gives $4\,\mu\mathrm{C}$; on $z=0$ the outward normal is $-\mathbf{a}_z$ and the flux is $-4\,\mu\mathrm{C}$. The faces $\rho=0$ and $\phi=0$ contribute nothing. Sum $72\,\mu\mathrm{C}$. Same number, which is Gauss’s law for $\mathbf{D}$.

### May 2023 Q11 — ring, then two point charges (5 marks)

Ring $y^2+z^2=4$, $x=0$, so it sits in the $yz$-plane, centre at the origin, radius $2\,\mathrm{m}$, $\rho_L=5\,\mu\mathrm{C/m}$.

$$
Q_{\mathrm{ring}}=5\times 10^{-6}\times 2\pi\times 2=6.283\times 10^{-5}\,\mathrm{C}.
$$

$P(3,0,0)$ is on the axis. Distance from any ring element to $P$ is $\sqrt{13}$. The transverse pieces cancel.

$$
D_x=\frac{Q\cdot 3}{4\pi(\sqrt{13})^3}=0.320\,\mu\mathrm{C/m^2},
\qquad
\mathbf{D}=0.320\,\mathbf{a}_x\ \mu\mathrm{C/m^2}.
$$

Two equal charges $Q$ at $(0,-3,0)$ and $(0,3,0)$. Their $y$ components cancel at $P$. Each is $\sqrt{18}$ away, and the $x$ piece of the unit vector is $1/\sqrt{2}$. Together

$$
D_x=\frac{Q}{36\pi\sqrt{2}}.
$$

Set this equal to $-0.320\times 10^{-6}$ so the total at $P$ is zero:

$$
Q=-51.2\,\mu\mathrm{C}.
$$

### May 2026 Q1B — $\mathbf{E}$ from $V$ (3 marks)

$$
V=V_0 e^{-x}\sin\frac{\pi y}{4}.
$$

$$
\mathbf{E}=-\nabla V=V_0 e^{-x}\sin\frac{\pi y}{4}\,\mathbf{a}_x
-V_0 e^{-x}\frac{\pi}{4}\cos\frac{\pi y}{4}\,\mathbf{a}_y.
$$

At $(1,1,0)$, $e^{-1}/\sqrt{2}=0.2601$ and $\sin(\pi/4)=\cos(\pi/4)=1/\sqrt{2}$:

$$
\mathbf{E}=0.2601\,V_0\,\mathbf{a}_x-0.2043\,V_0\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

### September 2026 Q3 — work along three spherical legs (6 marks)

$$
\mathbf{E}=5r\,\mathbf{a}_r+\frac{10}{r\sin\theta}\,\mathbf{a}_\phi\quad\mathrm{V/m}.
$$

Move $10\,\mu\mathrm{C}$ from the origin to $(1,\pi/4,\pi/2)$ along origin $\to(1,\pi/2,0)\to(1,\pi/2,\pi/2)\to(1,\pi/4,\pi/2)$.

The $\mathbf{a}_\phi$ term blows up on the $z$-axis, so check the path rather than assuming a potential.

- Leg 1, $r$ from $0$ to $1$ at $\theta=\pi/2$, $\phi=0$. Only $E_r$ contributes: $\int_0^1 5r\,dr=2.5$.
- Leg 2, $\phi$ from $0$ to $\pi/2$ at $r=1$, $\theta=\pi/2$. $E_\phi\cdot(r\sin\theta\,d\phi)=10\,d\phi$, so the integral is $5\pi$.
- Leg 3, $\theta$ from $\pi/2$ to $\pi/4$ at fixed $r$ and $\phi$. $\mathbf{E}$ has no $\mathbf{a}_\theta$ component, so the integral is $0$.

$$
\int\mathbf{E}\cdot d\mathbf{l}=2.5+5\pi=18.21\,\mathrm{V}.
$$

External work, same convention as February 2023 Q4:

$$
W=-10\times 10^{-6}\times 18.21=-182\,\mu\mathrm{J}.
$$

The same number is $Q(V_B-V_A)$ with $V=-2.5 r^2-10\phi$, which reproduces this path. Say which sign you are using. The field’s own work is $+182\,\mu\mathrm{J}$.

### September 2026 Q2 — charge at the centre of the triangle (6 marks)

Three charges $+Q$ at the corners of an equilateral triangle of side $a$. Distance from centre to a corner is $a/\sqrt{3}$.

Resultant push on one corner from the other two:

$$
\sqrt{3}\,\frac{1}{4\pi\varepsilon_0}\frac{Q^2}{a^2},
$$

outward along the bisector. The centre charge $q$ pulls back with

$$
\frac{1}{4\pi\varepsilon_0}\frac{Q|q|}{a^2/3}=\frac{3}{4\pi\varepsilon_0}\frac{Q|q|}{a^2}.
$$

$$
3|q|=\sqrt{3}\,Q,\qquad q=-\frac{Q}{\sqrt{3}}.
$$

The side $a$ cancels. The sign is negative.

### May 2026 Q1A — cone, vertex minus centre of the base (5 marks)

Empty cone, uniform $\sigma$, height and base radius both $h$. Vertex at the origin, axis along $z$, so the wall is $\rho=z$ and the slant element is $\sqrt{2}\,dz$.

A ring at height $z$ has radius $z$ and

$$
dQ=\sigma\,2\pi z\,\sqrt{2}\,dz.
$$

Every point of that ring is $z\sqrt{2}$ from the vertex, so

$$
dV_{\mathrm{vertex}}=\frac{1}{4\pi\varepsilon_0}\sigma\,2\pi\,dz,
\qquad
V_{\mathrm{vertex}}=\frac{\sigma h}{2\varepsilon_0}.
$$

The centre of the base is $(0,0,h)$. Distance from the ring to that point is $\sqrt{z^2+(h-z)^2}$. The integral gives

$$
V_{\mathrm{centre}}=\frac{\sigma h}{2\varepsilon_0}\ln(1+\sqrt{2}).
$$

$\ln(1+\sqrt{2})=0.8814$, so the vertex is higher:

$$
V_{\mathrm{vertex}}-V_{\mathrm{centre}}=\frac{\sigma h}{2\varepsilon_0}\bigl(1-\ln(1+\sqrt{2})\bigr)
=0.1186\,\frac{\sigma h}{2\varepsilon_0}.
$$

The vertex half is the easy marks: the $z$ cancels and you are left with $\sigma h/(2\varepsilon_0)$.

### February 2024 Q1 and Q2 — the two symbolic 4-mark results

Assemble a uniform sphere of radius $b$ and density $\rho_v$:

$$
W=\frac{4\pi\rho_v^2 b^5}{15\varepsilon}=\frac{3}{5}\frac{Q^2}{4\pi\varepsilon_0 b},\qquad
Q=\rho_v\frac{4}{3}\pi b^3.
$$

Inside, $E=\rho_v r/(3\varepsilon)$. Outside, $E=\rho_v b^3/(3\varepsilon r^2)$. Split $(\varepsilon/2)\int E^2\,dv$ into those two regions and add them.

Coaxial capacitor, radii $a<b$, length $L$, permittivity $\varepsilon$:

$$
C=\frac{2\pi\varepsilon L}{\ln(b/a)}.
$$

Gauss on a cylinder gives $E=\rho_L/(2\pi\varepsilon\rho)$ between the conductors, $V=\int_a^b E\,d\rho$, and $C=\rho_L L/V$.

## Practice

### P1

A solid sphere of radius $10\,\mathrm{cm}$ carries $1\,\mu\mathrm{C}$ uniformly. Find $E$ at $5\,\mathrm{cm}$ and at $20\,\mathrm{cm}$, in free space.

**Answer.** Surface field is $9\times 10^5\,\mathrm{V/m}$. At $5\,\mathrm{cm}$, inside, $E=4.5\times 10^5\,\mathrm{V/m}$. At $20\,\mathrm{cm}$, $E=2.25\times 10^5\,\mathrm{V/m}$. Both radial.

### P2

Infinite line, $\rho_L=5\,\mathrm{nC/m}$. Find $\mathbf{E}$ at $\rho=20\,\mathrm{cm}$.

**Answer.** $\mathbf{E}=450\,\mathbf{a}_\rho$ V/m. The factor is $\rho_L/(2\pi\varepsilon_0\rho)=1.8\times 10^{10}\times 5\times 10^{-9}/0.2$.

### P3

$V=3x^2 y-z$. Move $2\,\mu\mathrm{C}$ from $(1,1,1)$ to $(2,0,4)$. External work.

**Answer.** $V_A=2$, $V_B=-4$, $W=2\times 10^{-6}\times(-6)=-12\,\mu\mathrm{J}$.

### P4

Dipole $\mathbf{p}=2\,\mathbf{a}_z$ nC·m at the origin. Find $V$ at $(0,0,4)$ and at $(4,0,0)$.

**Answer.** On the axis, $V=9\times 10^9\times 2\times 10^{-9}/16=1.125\,\mathrm{V}$. In the equatorial plane $\mathbf{p}\cdot\mathbf{a}_R=0$, so $V=0$.

### P5

September 2026 Q4, read off the photo as follows and recompute before you look. Line $\rho_L=\pi\,\mathrm{nC/m}$ from $(0,2,0)$ to $(0,4,0)$. Arc radius $2\,\mathrm{m}$, $\rho_L=3\,\mathrm{nC/m}$, opening $20^\circ$. Sector $\rho$ from $1$ to $2$, $\rho_S=4\,\mathrm{nC/m^2}$, opening $20^\circ$. Point $P(0,0,5)$. If your sector angle is $10^\circ$ rather than $20^\circ$, halve $Q_C$ and $V_C$ only.

**Answer.** $Q_A=6.28\,\mathrm{nC}$, $V_A=9.69\,\mathrm{V}$. $Q_B=2.09\,\mathrm{nC}$, $V_B=3.50\,\mathrm{V}$. $Q_C=2.09\,\mathrm{nC}$, $V_C=3.60\,\mathrm{V}$. Total $16.8\,\mathrm{V}$.
