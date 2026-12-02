---
tags: [course/emft, endsem]
---

# Block 2 — Magnetostatics

About 32 marks on the three full-syllabus papers: a current element, $\mathbf{J}$ from a given $\mathbf{H}$, the field of a loop, force on a loop next to a long wire, and $\mathbf{B}=\nabla\times\mathbf{A}$ followed by a flux. Same shapes in May 2026 Q2 and Summer 2024 Q4a.

[[sem3/04-emft/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/04-emft/notes/endsem-blocks/01-waves-and-power|waves]] · next [[sem3/04-emft/notes/endsem-blocks/03-electrostatics|electrostatics]].

## Summary

A steady current makes a magnetic field and no accumulating charge. Biot–Savart is the field of one current element. Ampere replaces it when symmetry makes $H$ constant on a closed loop. If the paper hands you $\mathbf{H}(\rho)$ already, take the curl; the loop is only the check for a filament on the axis. $\mathbf{B}=\mu\mathbf{H}$ in a linear medium, and flux is the surface integral of $\mathbf{B}$. There is no magnetic charge, so $\nabla\cdot\mathbf{B}=0$, which is why $\mathbf{B}$ can be written as $\nabla\times\mathbf{A}$.

## Formulas

Biot–Savart. $\mathbf{R}$ is drawn from the element to the field point.

$$
d\mathbf{H}=\frac{I\,d\mathbf{l}\times\mathbf{a}_R}{4\pi R^2}=\frac{I\,d\mathbf{l}\times\mathbf{R}}{4\pi R^3}
$$

- $I\,d\mathbf{l}$ is in A·m. Its direction is the direction of the current.
- $R=|\mathbf{R}|$, and $\mathbf{a}_R=\mathbf{R}/R$.
- $d\mathbf{H}$ is in A/m. $d\mathbf{B}=\mu_0\,d\mathbf{H}$ in free space, in tesla.
- If $I\,d\mathbf{l}$ is parallel to $\mathbf{R}$, the cross product is zero and so is $d\mathbf{H}$.

Ampere, static.

$$
\oint\mathbf{H}\cdot d\mathbf{l}=I_{\mathrm{enc}},\qquad\nabla\times\mathbf{H}=\mathbf{J}
$$

- The loop uses $\mathbf{H}$, in A/m. Integrating $\mathbf{B}$ around the same loop gives $\mu$ times the current.
- Infinite wire along $z$: $\mathbf{H}=I/(2\pi\rho)\,\mathbf{a}_\phi$.
- For $\mathbf{H}=H_\phi(\rho)\,\mathbf{a}_\phi+H_z\mathbf{a}_z$, the volume current is

$$
J_z=\frac{1}{\rho}\frac{\partial}{\partial\rho}(\rho H_\phi)
$$

- A filament on the axis is $\lim_{\rho\to 0}2\pi\rho H_\phi$, in amperes. It can be there even when $J_z\to 0$.

Loop of radius $a$, current $I$, axis $z$.

$$
\mathbf{H}(0)=\frac{I}{2a}\,\mathbf{a}_z,\qquad
\mathbf{B}(z)=\frac{\mu_0 I a^2}{2(a^2+z^2)^{3/2}}\,\mathbf{a}_z
$$

- At the centre, $z=0$ and this is $\mu_0 I/(2a)$.
- Off the axis, the radial pieces cancel only on the axis. The formula is an on-axis formula.

Force on a current in a $\mathbf{B}$ field.

$$
d\mathbf{F}=I\,d\mathbf{l}\times\mathbf{B}
$$

- $I\,d\mathbf{l}$ in A·m gives the force on that element, in newtons.
- Two parallel wires with current in the same direction attract. Opposite directions repel. The force per metre on either wire is $\mu_0 I_1 I_2/(2\pi s)$.

Long wire along $z$ plus an equilateral loop of side $a$ whose base is parallel to the wire at distance $s$. With the base current opposite the wire,

$$
F=\frac{\mu_0 I^2}{2\pi}\left[\frac{a}{s}-\frac{2}{\sqrt{3}}\ln\left(1+\frac{\sqrt{3}\,a}{2s}\right)\right]
$$

directed away from the wire. Flip the whole vector if the base current runs with the wire. The two slanted sides cancel along the wire and add along the perpendicular.

Vector potential.

$$
\mathbf{B}=\nabla\times\mathbf{A},\qquad\nabla\cdot\mathbf{B}=0
$$

- $\mathbf{A}$ is in Wb/m. $\mathbf{B}$ is in T. Flux through a surface is $\int\mathbf{B}\cdot d\mathbf{S}$, in Wb.
- $\nabla\cdot\mathbf{A}=0$ is Coulomb gauge. Check it when they ask; it is a separate differentiation, and it is often zero on these papers.
- $\nabla\cdot\mathbf{B}=0$ follows because the divergence of any curl is zero. They still want the three partial derivatives written out once.

Cartesian curl, the one these papers use:

$$
B_x=\frac{\partial A_z}{\partial y}-\frac{\partial A_y}{\partial z},\quad
B_y=\frac{\partial A_x}{\partial z}-\frac{\partial A_z}{\partial x},\quad
B_z=\frac{\partial A_y}{\partial x}-\frac{\partial A_x}{\partial y}
$$

## Solved PYQs

### May 2023 Q1 — one current element (5 marks)

$$
I\,d\mathbf{l}=10^{-3}(2\mathbf{a}_x+4\mathbf{a}_y-\mathbf{a}_z)\ \mathrm{A\cdot m}
$$

at $A(-5,3,-2)$. Field point $B(3,-4,3)$.

$$
\mathbf{R}=8\mathbf{a}_x-7\mathbf{a}_y+5\mathbf{a}_z,\qquad R=\sqrt{138}=11.75\,\mathrm{m}.
$$

$$
(2,4,-1)\times(8,-7,5)=(13,-18,-46).
$$

$$
d\mathbf{H}=\frac{10^{-3}(13\mathbf{a}_x-18\mathbf{a}_y-46\mathbf{a}_z)}{4\pi R^3}.
$$

**(a)** $|13,-18,-46|=\sqrt{2609}=51.08$, so the unit vector is

$$
0.255\,\mathbf{a}_x-0.352\,\mathbf{a}_y-0.901\,\mathbf{a}_z.
$$

**(b)** $|d\mathbf{H}|=2.507\times 10^{-6}\,\mathrm{A/m}$.

**(c)** $d\mathbf{H}=0$ when the element is parallel to $\mathbf{R}$, so along $8\mathbf{a}_x-7\mathbf{a}_y+5\mathbf{a}_z$. Either sense works.

### May 2023 Q2 — $\mathbf{J}$ from $\mathbf{H}$ (5 marks)

For $0\le\rho\le 0.01\,\mathrm{m}$,

$$
\mathbf{H}=\frac{2}{\pi\rho}\left[1+\frac{10^7\rho^3}{6}\right]\mathbf{a}_\phi+8\mathbf{a}_z\quad\mathrm{A/m}.
$$

For $\rho>0.01\,\mathrm{m}$,

$$
\mathbf{H}=\frac{16}{3\pi\rho}\,\mathbf{a}_\phi+8\mathbf{a}_z\quad\mathrm{A/m}.
$$

Inside,

$$
\rho H_\phi=\frac{2}{\pi}+\frac{10^7}{3\pi}\rho^3,
\qquad
J_z=\frac{1}{\rho}\frac{d}{d\rho}(\rho H_\phi)=\frac{10^7\rho}{\pi}.
$$

The $8\mathbf{a}_z$ has zero curl. So

$$
\mathbf{J}=\frac{10^7\rho}{\pi}\,\mathbf{a}_z\ \mathrm{A/m^2}
\quad(0<\rho<0.01),
\qquad
\mathbf{J}=\mathbf{0}\quad(\rho>0.01).
$$

At $\rho=0$ the volume density is $0$. The filament is

$$
\lim_{\rho\to 0}2\pi\rho H_\phi=4\,\mathrm{A}
$$

on the $z$-axis, in the $+z$ direction. Outside, a loop encloses

$$
2\pi\rho\cdot\frac{16}{3\pi\rho}=\frac{32}{3}\,\mathrm{A},
$$

which is the $4\,\mathrm{A}$ filament plus $\int J_z\,2\pi\rho\,d\rho=20/3\,\mathrm{A}$ of distributed current. The largest distributed density is at $\rho=0.01$:

$$
|\mathbf{J}|_{\max}=\frac{10^5}{\pi}=3.183\times 10^4\,\mathrm{A/m^2}.
$$

For $\rho>0.01$, $|\mathbf{J}|=0$.

### May 2026 Q2B — loop, centre and axis (5 marks)

Radius $r$, current $I$, free space.

$$
\mathbf{B}(0)=\frac{\mu_0 I}{2r}\,\mathbf{a}_z,\qquad
\mathbf{H}(0)=\frac{I}{2r}\,\mathbf{a}_z.
$$

On the axis, at distance $z$ from the centre,

$$
\mathbf{B}(z)=\frac{\mu_0 I r^2}{2(r^2+z^2)^{3/2}}\,\mathbf{a}_z.
$$

The centre formula is this one at $z=0$. Direction is the right-hand rule on $I$.

### May 2026 Q2A — equilateral loop next to a long wire (5 marks)

Both carry current $I$. The loop has side $a$. The long wire is parallel to the base, a distance $s$ from it. The arrow on the apex is a clockwise circulation, so the base current is opposite the wire current.

$\mathbf{B}$ of the long wire at distance $x$ is $\mu_0 I/(2\pi x)$, perpendicular to the plane of the loop.

Force on the base, length $a$, at $x=s$:

$$
F_{\mathrm{base}}=\frac{\mu_0 I^2 a}{2\pi s},
$$

away from the wire, because the currents are opposite.

Each slanted side is farther from the wire, so its force points back toward the wire. The two of them together contribute

$$
F_{\mathrm{slants}}=-\frac{\mu_0 I^2}{\pi\sqrt{3}}\ln\left(1+\frac{\sqrt{3}\,a}{2s}\right)
$$

along the away-from-the-wire direction. Components parallel to the wire cancel. Net force, away from the wire:

$$
F=\frac{\mu_0 I^2}{2\pi}\left[\frac{a}{s}-\frac{2}{\sqrt{3}}\ln\left(1+\frac{\sqrt{3}\,a}{2s}\right)\right].
$$

If your reading of the arrow makes the base current run with the wire, reverse this vector. The magnitude is the same.

### May 2026 Q2C and Summer 2024 Q4a — the same $\mathbf{A}$ (5 marks, twice)

$$
\mathbf{A}=(2x^2 y+yz)\,\mathbf{a}_x+(xy^2-xz^3)\,\mathbf{a}_y-(6xyz-2x^2 y^2)\,\mathbf{a}_z\quad\mathrm{Wb/m}.
$$

**(i)** Curl.

$$
B_x=4x^2 y-6xz+3xz^2,
$$

$$
B_y=y+6yz-4xy^2,
$$

$$
B_z=-2x^2+y^2-z^3-z.
$$

**(ii)** Square $x=1$, $0<y<2$, $0<z<2$, with $d\mathbf{S}=dy\,dz\,\mathbf{a}_x$.

$$
B_x(1,y,z)=4y+3z^2-6z.
$$

$$
\int_0^2\int_0^2(4y+3z^2-6z)\,dy\,dz=16+(-8)=8\,\mathrm{Wb}.
$$

The $4y$ piece integrates to $16$. The $3z^2-6z$ piece integrates to $-8$.

**(iii)** Componentwise,

$$
\frac{\partial A_x}{\partial x}=4xy,\qquad
\frac{\partial A_y}{\partial y}=2xy,\qquad
\frac{\partial A_z}{\partial z}=-6xy.
$$

Sum: $4xy+2xy-6xy=0$, so $\nabla\cdot\mathbf{A}=0$.

And

$$
\frac{\partial B_x}{\partial x}=8xy-6z+3z^2,
$$

$$
\frac{\partial B_y}{\partial y}=1+6z-8xy,
$$

$$
\frac{\partial B_z}{\partial z}=-3z^2-1.
$$

Sum: $0$. That is $\nabla\cdot\mathbf{B}=0$. It also follows at once because $\mathbf{B}$ is a curl.

### Summer 2024 Q1(i) — force on a given element (2 marks)

$$
\mathbf{B}=2\mathbf{a}_x+6\mathbf{a}_y\ \mathrm{Wb/m^2},\qquad
I\,d\mathbf{l}=0.3\times 10^{-3}\,\mathbf{a}_x\ \mathrm{A\cdot m}.
$$

$\mathrm{Wb/m^2}$ is tesla. The cross product keeps only the $y$ part of $\mathbf{B}$:

$$
I\,d\mathbf{l}\times\mathbf{B}=1.8\times 10^{-3}\,\mathbf{a}_z\ \mathrm{N}.
$$

That is the force on the element they gave you. A “per metre” reading is the same number if $0.3\,\mathrm{mA\cdot m}$ is $0.3\,\mathrm{mA}$ through a $1\,\mathrm{m}$ length.

## Practice

### P1

A long wire on the $z$-axis carries $8\,\mathrm{A}$ in free space. Find $\mathbf{H}$ and $\mathbf{B}$ at $\rho=4\,\mathrm{cm}$. What does an Amperian loop of that radius equal?

**Answer.** $\mathbf{H}=31.83\,\mathbf{a}_\phi$ A/m. $\mathbf{B}=4.00\times 10^{-5}\,\mathbf{a}_\phi$ T. The loop equals $8\,\mathrm{A}$. The integral of $\mathbf{B}$ around it is $\mu_0$ times $8$, which is a different statement.

### P2

A loop of radius $5\,\mathrm{cm}$ carries $3\,\mathrm{A}$. Find $\mathbf{B}$ at the centre and at $z=12\,\mathrm{cm}$ on the axis. Free space.

**Answer.** Centre: $\mu_0 I/(2a)=3.77\times 10^{-5}$ T. At $12\,\mathrm{cm}$: $a^2+(z)^2=0.0169$, $(a^2+z^2)^{3/2}=2.197\times 10^{-3}$, so $B=2.14\times 10^{-6}$ T, both along the axis.

### P3

$$
\mathbf{A}=y\,\mathbf{a}_x+x\,\mathbf{a}_y+xy\,\mathbf{a}_z\ \mathrm{Wb/m}.
$$

Find $\mathbf{B}$, and the flux through the square $z=0$, $0<x<1$, $0<y<1$, with $d\mathbf{S}=\mathbf{a}_z\,dx\,dy$.

**Answer.** $\mathbf{B}=x\,\mathbf{a}_x-y\,\mathbf{a}_y$. $B_z=0$, so the flux is $0$. $\nabla\cdot\mathbf{B}=0$ holds. (Curl: $B_x=\partial A_z/\partial y-\partial A_y/\partial z=x$, $B_y=\partial A_x/\partial z-\partial A_z/\partial x=-y$, $B_z=\partial A_y/\partial x-\partial A_x/\partial y=1-1=0$.)

### P4

Two long parallel wires, $2\,\mathrm{m}$ apart, carry $10\,\mathrm{A}$ in opposite directions. Find the force per metre on either wire, and say whether it is attractive.

**Answer.** $\mu_0 I_1 I_2/(2\pi s)=10^{-5}\,\mathrm{N/m}$, repulsive.
