---
tags: [course/emft, endsem]
---

# Block 6 — Vector calculus

About 7 marks standing alone on the endsems (a circulation, one Stokes question), and a large part of every mid. Do this last, or spend 25 minutes on the operator card before block 2 if a curl still looks blank. The divergences and the flux integrals inside the earlier blocks use exactly these operators.

[[sem3/04-emft/notes/endsem-blocks/00-one-day|Order]] · previous [[sem3/04-emft/notes/endsem-blocks/05-boundaries|boundaries]]. The longer mid drill is [[sem3/04-emft/notes/vc-es-drill|vc-es drill]].

## Summary

Three operations, and the integrals that match them. Gradient of a scalar is the uphill vector, and $\mathbf{E}=-\nabla V$. Divergence is outflow per unit volume; on a closed surface, integrate the divergence over the volume before you draw six faces. Curl is circulation per unit area; Stokes turns the rim into a surface integral of the curl. The coordinate system is the one the limits are written in.

## Formulas

Cartesian.

$$
\nabla\cdot\mathbf{A}=\frac{\partial A_x}{\partial x}+\frac{\partial A_y}{\partial y}+\frac{\partial A_z}{\partial z}
$$

$$
\nabla\times\mathbf{A}
=\left(\frac{\partial A_z}{\partial y}-\frac{\partial A_y}{\partial z}\right)\mathbf{a}_x
+\left(\frac{\partial A_x}{\partial z}-\frac{\partial A_z}{\partial x}\right)\mathbf{a}_y
+\left(\frac{\partial A_y}{\partial x}-\frac{\partial A_x}{\partial y}\right)\mathbf{a}_z
$$

Cylindrical divergence, the one in May 2023 Q10:

$$
\nabla\cdot\mathbf{A}=\frac{1}{\rho}\frac{\partial}{\partial\rho}(\rho A_\rho)+\frac{1}{\rho}\frac{\partial A_\phi}{\partial\phi}+\frac{\partial A_z}{\partial z}
$$

Cylindrical curl, $z$ component, which is all May 2026 Q1C needs on $z=0$:

$$
(\nabla\times\mathbf{A})_z=\frac{1}{\rho}\frac{\partial}{\partial\rho}(\rho A_\phi)-\frac{1}{\rho}\frac{\partial A_\rho}{\partial\phi}
$$

Spherical volume and the two area elements that change:

$$
dv=r^2\sin\theta\,dr\,d\theta\,d\phi
$$

$$
dS_r=r^2\sin\theta\,d\theta\,d\phi,\qquad
dS_\theta=r\sin\theta\,dr\,d\phi,\qquad
dS_\phi=r\,dr\,d\theta
$$

The $\phi$ face has no $\sin\theta$.

$$
\oint_S\mathbf{A}\cdot d\mathbf{S}=\int_V(\nabla\cdot\mathbf{A})\,dv
$$

$$
\oint_C\mathbf{A}\cdot d\mathbf{l}=\int_S(\nabla\times\mathbf{A})\cdot d\mathbf{S}
$$

Right-hand rule: fingers around the rim in the direction you integrate, thumb along $d\mathbf{S}$.

Cartesian from spherical, when a distance is asked. Do not subtract $r$, $\theta$, $\phi$ from each other.

$$
x=r\sin\theta\cos\phi,\qquad
y=r\sin\theta\sin\phi,\qquad
z=r\cos\theta
$$

Angle between a line and a surface. Let $\mathbf{d}$ be the direction of the line and $\mathbf{n}=\nabla f$ the normal of the surface $f=0$. The angle $\varphi$ between the line and the normal satisfies

$$
\cos\varphi=\frac{|\mathbf{n}\cdot\mathbf{d}|}{|\mathbf{n}|\,|\mathbf{d}|}
$$

The angle with the tangent plane is $90^\circ-\varphi$. That is the angle at which the line meets the surface.

## Solved PYQs

### February 2023 Q2 — spherical box (6 marks)

$3<r<5$, $0.1\pi<\theta<0.3\pi$, $1.2\pi<\phi<1.6\pi$.

**(a)** Volume.

$$
\int_3^5 r^2\,dr=\frac{98}{3},\qquad
\int_{0.1\pi}^{0.3\pi}\sin\theta\,d\theta=0.3633,\qquad
\Delta\phi=0.4\pi.
$$

$$
V=\frac{98}{3}\times 0.3633\times 0.4\pi=14.91\,\mathrm{m^3}.
$$

**(b)** Distance from $A(3,\ 0.1\pi,\ 1.2\pi)$ to $B(5,\ 0.3\pi,\ 1.6\pi)$. Convert, then subtract.

$$
A=(-0.750,\ -0.545,\ 2.853),\qquad
B=(1.250,\ -3.847,\ 2.939),
$$

$$
|B-A|=3.862\,\mathrm{m}.
$$

**(c)** Six faces.

- $r=5$: $11.41\,\mathrm{m^2}$. $r=3$: $4.11\,\mathrm{m^2}$.
- $\theta=0.1\pi$: $3.11\,\mathrm{m^2}$. $\theta=0.3\pi$: $8.13\,\mathrm{m^2}$.
- Each $\phi$ face: $\int_3^5 r\,dr\times\Delta\theta=8\times 0.2\pi=5.03\,\mathrm{m^2}$, and there are two.

Total area $36.81\,\mathrm{m^2}$.

### February 2023 Q3 — divergence, then one face (6 marks)

$$
\mathbf{D}=2x(1+z^2)\,\mathbf{a}_x+2x^2 z\,\mathbf{a}_z\quad\mathrm{nC/m^2}.
$$

Cartesian, no $y$ component, no symmetry worth a Gaussian surface.

$$
\rho_v=\nabla\cdot\mathbf{D}=2(1+z^2)+2x^2\quad\mathrm{nC/m^3}.
$$

Flux through $z=1$, $0<x<2$, $0<y<3$. On that face $d\mathbf{S}=dx\,dy\,\mathbf{a}_z$ and $D_z=2x^2$.

$$
\Psi=\int_0^3\int_0^2 2x^2\,dx\,dy=16\,\mathrm{nC}.
$$

### May 2026 Q1C — circulation around a $60^\circ$ wedge (2 marks)

$$
\mathbf{A}=\rho\cos\phi\,\mathbf{a}_\rho+z\sin\phi\,\mathbf{a}_z,
$$

rim of $0\le\rho\le 2$, $0\le\phi\le 60^\circ$, $z=0$.

On $z=0$ the $z$ component of the curl is $\sin\phi$, and $d\mathbf{S}=\rho\,d\rho\,d\phi\,\mathbf{a}_z$ for the anticlockwise rim.

$$
\int_0^{\pi/3}\int_0^2\sin\phi\cdot\rho\,d\rho\,d\phi
=\left(\int_0^2\rho\,d\rho\right)\left(\int_0^{\pi/3}\sin\phi\,d\phi\right)
=2\times\frac12=1.
$$

The same $1$ comes from the three edges: $\int\rho\,d\rho=2$ along $\phi=0$, zero on the arc because $A_\phi=0$, and $-1$ coming back along $\phi=\pi/3$.

### Summer 2024 Q5b — curl, flux of a cube, circulation (5 marks)

$$
\mathbf{G}=(16xy-z)\,\mathbf{a}_x+8z^3\,\mathbf{a}_y-x\,\mathbf{a}_z.
$$

$$
\nabla\times\mathbf{G}=-24z^2\,\mathbf{a}_x-16x\,\mathbf{a}_z.
$$

The curl is not zero, so $\mathbf{G}$ is not conservative.

Flux out of the cube $0<x,y,z<1$. Divergence is faster than six faces:

$$
\nabla\cdot\mathbf{G}=16y,
\qquad
\int_0^1\int_0^1\int_0^1 16y\,dx\,dy\,dz=8.
$$

Circulation around the square $z=0$, $0<x<1$, $0<y<1$, anticlockwise. Thumb along $+\mathbf{a}_z$, and $(\nabla\times\mathbf{G})\cdot\mathbf{a}_z=-16x$.

$$
\int_0^1\int_0^1(-16x)\,dx\,dy=-8.
$$

Directly: the bottom, the right, and the left edges contribute $0$ at $z=0$. The top edge, $y=1$, $x$ from $1$ to $0$, contributes $\int_1^0 16x\,dx=-8$.

### February 2024 Q5 — line through an ellipsoid (3 marks)

Line $x=y=2z$ meets $x^2+y^2+2z^2=10$.

Put $(2t,2t,t)$ into the ellipsoid: $10t^2=10$, so $t=\pm 1$. The points are $(2,2,1)$ and $(-2,-2,-1)$.

$f=x^2+y^2+2z^2-10$, so $\mathbf{n}=\nabla f=(2x,2y,4z)$. At $(2,2,1)$, $\mathbf{n}=(4,4,4)$. The line direction is $\mathbf{d}=(2,2,1)$.

$$
\cos\varphi=\frac{16}{\sqrt{48}\cdot 3}=\frac{4}{3\sqrt{3}}=0.7698,
\qquad\varphi=39.7^\circ
$$

between the line and the normal. The angle with the surface is

$$
90^\circ-39.7^\circ=50.3^\circ.
$$

The opposite point has the opposite normal and the same angles.

## Practice

### P1

$\mathbf{D}=2x\,\mathbf{a}_x+3y\,\mathbf{a}_y+4z\,\mathbf{a}_z$ nC/m². Find $\rho_v$, and the total flux out of $0<x<1$, $0<y<2$, $0<z<3$.

**Answer.** $\rho_v=9\,\mathrm{nC/m^3}$. Flux $=9\times 1\times 2\times 3=54\,\mathrm{nC}$.

### P2

$\mathbf{F}=-y\,\mathbf{a}_x+x\,\mathbf{a}_y$ around the unit circle in the $xy$-plane, anticlockwise. Use Stokes.

**Answer.** $\nabla\times\mathbf{F}=2\mathbf{a}_z$. Flux through the unit disk is $2\pi$. The circulation is $2\pi$.

### P3

Convert the point $(3,4,12)$ to cylindrical and to spherical.

**Answer.** $\rho=5$, $\phi=\tan^{-1}(4/3)=53.13^\circ$, $z=12$. $r=13$, $\theta=\cos^{-1}(12/13)=22.62^\circ$, same $\phi$.

May 2023 Q10, the cylindrical divergence that returns $72\,\mu\mathrm{C}$, is worked in [[sem3/04-emft/notes/endsem-blocks/03-electrostatics|electrostatics]].
