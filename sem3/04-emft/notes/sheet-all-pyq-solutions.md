---
tags: [course/emft, endsem]
---

# Every question on the three 50-mark papers

Read one question, cover the steps, and try the first line before you look. Papers are May 2026, then Summer 2024, then May 2023. Each question is written out, then solved from the definitions.

## May 2026

### Q1A. Cone

A conical surface (an empty ice-cream cone) carries a uniform charge density $\sigma$. The height and the base radius are both $h$. Find the potential difference between the vertex and the centre of the base.

Put the vertex at the origin and the axis along $z$. The wall is the line $\rho=z$. A ring at height $z$ has radius $z$. The slant of a short piece is $\sqrt{2}\,dz$, so

$$
dQ=\sigma\,2\pi z\sqrt{2}\,dz.
$$

Every point of that ring is $z\sqrt{2}$ from the vertex, and $z$ cancels:

$$
dV_{\mathrm{vertex}}=\frac{1}{4\pi\varepsilon_0}\sigma\,2\pi\,dz,\qquad
V_{\mathrm{vertex}}=\frac{\sigma h}{2\varepsilon_0}.
$$

The centre of the base is $(0,0,h)$. The distance from the ring to that point is $\sqrt{z^2+(h-z)^2}$. That integral gives

$$
V_{\mathrm{centre}}=\frac{\sigma h}{2\varepsilon_0}\ln(1+\sqrt{2}).
$$

$\ln(1+\sqrt{2})=0.881$. The vertex is higher:

$$
V_{\mathrm{vertex}}-V_{\mathrm{centre}}=\frac{\sigma h}{2\varepsilon_0}\bigl(1-\ln(1+\sqrt{2})\bigr)
=0.119\,\frac{\sigma h}{2\varepsilon_0}.
$$

If time is gone, write the vertex half $\sigma h/(2\varepsilon_0)$ and stop.

### Q1B. Field from a given potential

Find $\mathbf{E}$ at $(1,1,0)$ if

$$
V=V_0 e^{-x}\sin\frac{\pi y}{4}.
$$

$\mathbf{E}=-\nabla V$. Differentiate with respect to $x$, then with respect to $y$. There is no $z$.

$$
\mathbf{E}=V_0 e^{-x}\sin\frac{\pi y}{4}\,\mathbf{a}_x
-V_0 e^{-x}\frac{\pi}{4}\cos\frac{\pi y}{4}\,\mathbf{a}_y.
$$

At $(1,1,0)$, $\sin(\pi/4)=\cos(\pi/4)=1/\sqrt{2}$ and $e^{-1}/\sqrt{2}=0.260$.

$$
\mathbf{E}=0.260\,V_0\,\mathbf{a}_x-0.204\,V_0\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

### Q1C. Wedge

$$
\mathbf{A}=\rho\cos\phi\,\mathbf{a}_\rho+z\sin\phi\,\mathbf{a}_z.
$$

Find the circulation around the edge of the wedge $0\le\rho\le 2$, $0\le\phi\le 60^\circ$, $z=0$.

The circulation equals the flux of the curl through the flat wedge. The $z$-component of the curl on $z=0$ is $\sin\phi$, and $dS=\rho\,d\rho\,d\phi$.

$$
\int_0^{\pi/3}\sin\phi\,d\phi\times\int_0^2\rho\,d\rho=\frac12\times 2=1.
$$

### Q2A. Equilateral loop beside a long wire

A long wire and an equilateral loop of side $a$ both carry current $I$. The wire is parallel to the base, a distance $s$ from it. The base current is opposite the wire current. Find the force on the loop.

The wire’s field at distance $x$ is $\mu_0 I/(2\pi x)$, into or out of the page. Force on a straight piece is $I\,d\mathbf{l}\times\mathbf{B}$.

The base has length $a$ and sits at $x=s$, so its force has size $\mu_0 I^2 a/(2\pi s)$ and points away from the wire, because the currents are opposite.

The two slanted sides are farther from the wire. Their forces point back toward the wire, and the pieces parallel to the wire cancel. Together they contribute

$$
\frac{\mu_0 I^2}{\pi\sqrt{3}}\ln\left(1+\frac{\sqrt{3}\,a}{2s}\right)
$$

toward the wire. Net force, away from the wire:

$$
F=\frac{\mu_0 I^2}{2\pi}\left[\frac{a}{s}-\frac{2}{\sqrt{3}}\ln\left(1+\frac{\sqrt{3}\,a}{2s}\right)\right].
$$

### Q2B. Loop, centre and axis

A circular ring of radius $r$ carries current $I$ in free space. Find $\mathbf{H}$ and $\mathbf{B}$ at the centre, and $\mathbf{B}$ on the axis at distance $z$.

Right-hand rule: fingers along $I$, thumb is the axis.

$$
\mathbf{H}(0)=\frac{I}{2r}\mathbf{a}_z,\qquad
\mathbf{B}(0)=\frac{\mu_0 I}{2r}\mathbf{a}_z.
$$

$$
\mathbf{B}(z)=\frac{\mu_0 I r^2}{2(r^2+z^2)^{3/2}}\mathbf{a}_z.
$$

At $z=0$ the axis formula becomes the centre formula.

### Q2C. Vector potential, then flux

In free space

$$
\mathbf{A}=(2x^2 y+yz)\,\mathbf{a}_x+(xy^2-xz^3)\,\mathbf{a}_y-(6xyz-2x^2 y^2)\,\mathbf{a}_z\quad\mathrm{Wb/m}.
$$

(i) Find $\mathbf{B}$. (ii) Find the flux through the square $x=1$, $0<y<2$, $0<z<2$. (iii) Show $\nabla\cdot\mathbf{A}=0$.

$\mathbf{B}=\nabla\times\mathbf{A}$. One component at a time:

$$
B_x=\frac{\partial A_z}{\partial y}-\frac{\partial A_y}{\partial z}=4x^2 y-6xz+3xz^2,
$$

$$
B_y=\frac{\partial A_x}{\partial z}-\frac{\partial A_z}{\partial x}=y+6yz-4xy^2,
$$

$$
B_z=\frac{\partial A_y}{\partial x}-\frac{\partial A_x}{\partial y}=-2x^2+y^2-z^3-z.
$$

On $x=1$ the face uses only $B_x$, and $dS=dy\,dz$:

$$
B_x(1,y,z)=4y+3z^2-6z.
$$

$$
\int_0^2\int_0^2(4y+3z^2-6z)\,dy\,dz=16+(-8)=8\,\mathrm{Wb}.
$$

$$
\frac{\partial A_x}{\partial x}+\frac{\partial A_y}{\partial y}+\frac{\partial A_z}{\partial z}=4xy+2xy-6xy=0.
$$

### Q3A. Wave equation, then $\alpha$ and $\beta$

Using Maxwell’s equations, derive the wave equation in a linear medium. From the propagation constant, write $\alpha$ and $\beta$, and say what they become for a good conductor, a good dielectric, and a lossless medium.

Start from

$$
\nabla\times\mathbf{E}=-\mu\frac{\partial\mathbf{H}}{\partial t},\qquad
\nabla\times\mathbf{H}=\sigma\mathbf{E}+\varepsilon\frac{\partial\mathbf{E}}{\partial t}.
$$

Curl the first equation and substitute the second:

$$
\nabla\times\nabla\times\mathbf{E}=-\mu\sigma\frac{\partial\mathbf{E}}{\partial t}-\mu\varepsilon\frac{\partial^2\mathbf{E}}{\partial t^2}.
$$

Use $\nabla\times\nabla\times\mathbf{E}=\nabla(\nabla\cdot\mathbf{E})-\nabla^2\mathbf{E}$. In a charge-free region $\nabla\cdot\mathbf{E}=0$, so

$$
\nabla^2\mathbf{E}=\mu\sigma\frac{\partial\mathbf{E}}{\partial t}+\mu\varepsilon\frac{\partial^2\mathbf{E}}{\partial t^2}.
$$

A wave $e^{-\gamma z}e^{j\omega t}$ turns that into $\gamma^2=j\omega\mu(\sigma+j\omega\varepsilon)$. Write $\gamma=\alpha+j\beta$ and take the real and imaginary parts:

$$
\alpha=\omega\sqrt{\frac{\mu\varepsilon}{2}}\left[\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}-1\right]^{1/2},
$$

$$
\beta=\omega\sqrt{\frac{\mu\varepsilon}{2}}\left[\sqrt{1+\left(\frac{\sigma}{\omega\varepsilon}\right)^2}+1\right]^{1/2}.
$$

Good conductor, $\sigma\gg\omega\varepsilon$: $\alpha=\beta=\sqrt{\omega\mu\sigma/2}$, and $\delta=1/\alpha$. Good dielectric, $\sigma\ll\omega\varepsilon$: $\alpha$ is small and $\beta\approx\omega\sqrt{\mu\varepsilon}$. Lossless, $\sigma=0$: $\alpha=0$ and $\beta=\omega\sqrt{\mu\varepsilon}$.

### Q3B. Polarisation

Derive the condition for linear, circular, and elliptical polarisation from the locus of the tip of $\mathbf{E}$.

Write the two transverse pieces as cosines. If they share one phase, the tip moves on a straight line: linear. If the amplitudes are equal and the phases differ by $90^\circ$, the tip moves on a circle: circular. Any other pair of amplitudes or phases gives an ellipse.

### Q4A. Wave that also varies in $x$

In air,

$$
\mathbf{E}=0.1\sin(10\pi x)\cos(6\pi\times 10^9 t-\beta z)\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

Find $\mathbf{H}$, $\beta$, and the time-average power.

$\omega=6\pi\times 10^9$ and $k_x=10\pi$. In air $\omega/c=20\pi$. The $x$ variation uses up part of the wavenumber:

$$
\beta=\sqrt{(20\pi)^2-(10\pi)^2}=10\pi\sqrt{3}=54.41\,\mathrm{rad/m}.
$$

Faraday, $\nabla\times\mathbf{E}=-\mu_0\partial\mathbf{H}/\partial t$, on this one $y$-component gives

$$
H_x=-(2.297\times 10^{-4})\sin(10\pi x)\cos(\omega t-\beta z),
$$

$$
H_z=-(1.326\times 10^{-4})\cos(10\pi x)\sin(\omega t-\beta z),
$$

in A/m. The coefficients are $0.1\beta/(\mu_0\omega)$ and $0.1\times 10\pi/(\mu_0\omega)$.

$H_z$ is a sine while $E_y$ is a cosine, so their average power is zero. The $z$-component of $\mathbf{E}\times\mathbf{H}$ averages to

$$
\mathbf{S}_{\mathrm{av}}=1.149\times 10^{-5}\sin^2(10\pi x)\,\mathbf{a}_z\quad\mathrm{W/m^2}.
$$

### Q4B. Dielectric boundary, $\mathbf{E}$ and $\mathbf{D}$

$z=0$ separates $\varepsilon_{r1}=2$ and $\varepsilon_{r2}=3$. In region 1,

$$
\mathbf{E}_1=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+(5+z)\,\mathbf{a}_z.
$$

Find $\mathbf{E}_2$ and $\mathbf{D}_2$.

The boundary conditions are about the plane, so put $z=0$ first:

$$
\mathbf{E}_1=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+5\mathbf{a}_z.
$$

$x$ and $y$ are copied. Normal $D$: $2\varepsilon_0\cdot 5=3\varepsilon_0 E_{z2}$, so $E_{z2}=10/3$.

$$
\mathbf{E}_2=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+\frac{10}{3}\mathbf{a}_z,
$$

$$
\mathbf{D}_2=\varepsilon_2\mathbf{E}_2=6\varepsilon_0 y\,\mathbf{a}_x-9\varepsilon_0 x\,\mathbf{a}_y+10\varepsilon_0\,\mathbf{a}_z,
$$

on $z=0$.

### Q4C. Same plane, $\mathbf{H}$ and $\mathbf{B}$

$\varepsilon_{r1}=2$, $\varepsilon_{r2}=3$, and

$$
\mathbf{H}_1=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+(5+z)\,\mathbf{a}_z.
$$

Find $\mathbf{H}_2$ and $\mathbf{B}_2$.

No $\mu_r$ is printed, so $\mu=\mu_0$ on both sides. Tangential $H$ is copied. Normal $B$ is copied, and the same $\mu$ means normal $H$ is copied too. At $z=0$,

$$
\mathbf{H}_2=2y\,\mathbf{a}_x-3x\,\mathbf{a}_y+5\mathbf{a}_z,\qquad
\mathbf{B}_2=\mu_0\mathbf{H}_2.
$$

$E_z$ jumped in Q4B because $\varepsilon$ changed. $H_z$ does not jump here.

## Summer 2024

### Q1(i). Force on one element

$$
\mathbf{B}=2\mathbf{a}_x+6\mathbf{a}_y\ \mathrm{Wb/m^2},\qquad
I\,d\mathbf{l}=0.3\times 10^{-3}\,\mathbf{a}_x\ \mathrm{A\cdot m}.
$$

$\mathrm{Wb/m^2}$ is tesla. $\mathbf{a}_x\times 6\mathbf{a}_y=6\mathbf{a}_z$.

$$
d\mathbf{F}=1.8\times 10^{-3}\,\mathbf{a}_z\ \mathrm{N}.
$$

### Q1(ii). Flux polynomial

$$
\phi=10t^2+5t+6\ \mathrm{mWb}.
$$

$$
v=-(20t+5)\,\mathrm{mV}.
$$

At $t=15\,\mathrm{s}$, $v=-305\,\mathrm{mV}$.

### Q1(iii). Displacement current in a capacitor

Area $15\,\mathrm{cm^2}$, separation $6\,\mathrm{mm}$, $\varepsilon=3\varepsilon_0$, $v=25\sin(100t)\,\mathrm{V}$. Find $I_d$.

$$
A=1.5\times 10^{-3}\,\mathrm{m^2},\quad d=6\times 10^{-3}\,\mathrm{m}.
$$

$$
C=\frac{3\varepsilon_0 A}{d}=6.63\times 10^{-12}\,\mathrm{F}.
$$

$$
\frac{dv}{dt}=2500\cos(100t),\qquad
I_d=1.66\times 10^{-8}\cos(100t)\ \mathrm{A}.
$$

### Q1(iv). Boundary angle, incoming angle missing

$\varepsilon_{r1}=9$, $\varepsilon_{r2}=8$. The paper does not give the incoming angle. What you can write is

$$
\frac{\tan\theta_1}{\tan\theta_2}=\frac{9}{8},
$$

with $\theta$ measured from the normal. Say the incoming angle was not printed.

### Q1(v). Skin depth in aluminium

$f=6.4\,\mathrm{MHz}$, $\sigma=3.82\times 10^7\,\mathrm{S/m}$, $\mu_r=1$.

$$
\delta=\sqrt{\frac{2}{\omega\mu_0\sigma}}=0.0322\,\mathrm{mm}.
$$

### Q1(vi). Normal reflection

Off the 10 Nov list. Air onto $\mu_r=8$, $\varepsilon_r=2$.

$$
\eta_2=2\eta_0,\qquad\Gamma=\frac{2\eta_0-\eta_0}{2\eta_0+\eta_0}=\frac13.
$$

### Q2a. Rotating loop

Rectangle $3\,\mathrm{cm}$ by $4\,\mathrm{cm}$, $0.1\,\Omega$ on one side. $\mathbf{B}=50\,\mathrm{mWb/m^2}\,\mathbf{a}_x$. At $t=0$ the loop is in the $yz$-plane. Rotation $50\,\mathrm{Hz}$.

$$
A=1.2\times 10^{-3}\,\mathrm{m^2},\quad B=0.05\,\mathrm{T},\quad\omega=100\pi.
$$

$$
v=0.01885\sin(100\pi t)\,\mathrm{V}.
$$

At $t=1\,\mathrm{ms}$, $v=5.82\,\mathrm{mV}$.

### Q2b. Free-space wave

$$
\mathbf{E}=20\sin(10^8 t-\beta z)\,\mathbf{a}_y\quad\mathrm{V/m},
$$

$\sigma=0$, $\mu=\mu_0$, $\varepsilon=\varepsilon_0$.

$$
\beta=\frac{10^8}{3\times 10^8}=\frac13,\qquad
\mathbf{H}=-\frac{1}{6\pi}\sin\left(10^8 t-\frac{z}{3}\right)\mathbf{a}_x\quad\mathrm{A/m}.
$$

### Q3a. Good conductor

$$
\mathbf{E}=8\,e^{-\alpha z}\sin(1.8\times 10^8 t-\beta z)\,\mathbf{a}_y\quad\mathrm{V/m},
$$

$\mu_r=20$, $\varepsilon_r=4$, $\sigma=2\,\mathrm{S/m}$.

$$
\omega\varepsilon=6.37\times 10^{-3},\qquad\frac{\sigma}{\omega\varepsilon}=314.
$$

The ratio is huge, so

$$
\alpha=\beta=\sqrt{\frac{\omega\mu\sigma}{2}}=67.26\,\mathrm{m^{-1}},\qquad\delta=14.9\,\mathrm{mm},
$$

$$
\eta_c=47.56\angle 45^\circ\,\Omega.
$$

Travel $+z$ and $\mathbf{E}$ along $y$ put $\mathbf{H}$ along $-x$, smaller by $|\eta_c|$ and later by $45^\circ$:

$$
\mathbf{H}=-0.168\,e^{-\alpha z}\sin(\omega t-\beta z-45^\circ)\,\mathbf{a}_x\quad\mathrm{A/m}.
$$

$8/47.56=0.168$.

### Q3b. Power through a ring of area

$$
\mathbf{E}=\frac{40}{\rho}\sin(\omega t-2z)\,\mathbf{a}_\rho\quad\mathrm{V/m},
$$

$\mu=\mu_0$, $\varepsilon=4.5\varepsilon_0$. The surface is $z=1$, $2\,\mathrm{mm}<\rho<3\,\mathrm{mm}$, $0<\phi<2\pi$. Find the power through it.

The $2$ in the sine is $\beta$.

$$
v=\frac{c}{\sqrt{4.5}}=1.414\times 10^8,\qquad
\omega=\beta v=2.828\times 10^8,\qquad
\eta=\frac{120\pi}{\sqrt{4.5}}=177.7\,\Omega.
$$

$$
S_{\mathrm{av}}=\frac{1}{2\eta}\left(\frac{40}{\rho}\right)^2
$$

along $+z$. Multiply by $dS=\rho\,d\rho\,d\phi$. One $\rho$ cancels:

$$
P=\frac{1600\pi}{\eta}\ln(1.5)=11.47\,\mathrm{W}.
$$

The medium is lossless, so $z=1$ does not change the amplitude.

### Q4a. Same vector potential as May 2026 Q2C

Same $\mathbf{A}$, same curl, same flux $8\,\mathrm{Wb}$ through $x=1$, $0<y<2$, $0<z<2$, and $\nabla\cdot\mathbf{A}=0$. Use the steps under May 2026 Q2C.

### Q5b. Curl, flux of a cube, circulation

$$
\mathbf{G}=(16xy-z)\,\mathbf{a}_x+8z^3\,\mathbf{a}_y-x\,\mathbf{a}_z.
$$

$$
\nabla\times\mathbf{G}=-24z^2\,\mathbf{a}_x-16x\,\mathbf{a}_z.
$$

The curl is not zero, so $\mathbf{G}$ is not conservative.

$$
\nabla\cdot\mathbf{G}=16y,\qquad
\int_{\mathrm{cube}}16y\,dV=8.
$$

Circulation on $z=0$, $0<x<1$, $0<y<1$:

$$
\int_0^1\int_0^1(-16x)\,dx\,dy=-8.
$$

## May 2023

### Q1. One current element

$$
I\,d\mathbf{l}=10^{-3}(2\mathbf{a}_x+4\mathbf{a}_y-\mathbf{a}_z)\ \mathrm{A\cdot m}
$$

at $A(-5,3,-2)$. Field point $B(3,-4,3)$.

(a) Unit vector along $d\mathbf{H}$. (b) $|d\mathbf{H}|$. (c) Direction of $I\,d\mathbf{l}$ so that $d\mathbf{H}=\mathbf{0}$.

$$
\mathbf{R}=8\mathbf{a}_x-7\mathbf{a}_y+5\mathbf{a}_z,\qquad R=\sqrt{138}=11.75.
$$

$$
(2,4,-1)\times(8,-7,5)=(13,-18,-46),\qquad|(13,-18,-46)|=51.08.
$$

(a) $0.255\mathbf{a}_x-0.352\mathbf{a}_y-0.901\mathbf{a}_z$.

(b) $|d\mathbf{H}|=2.51\times 10^{-6}\,\mathrm{A/m}$.

(c) Along $\mathbf{R}$, that is $8\mathbf{a}_x-7\mathbf{a}_y+5\mathbf{a}_z$.

### Q2. Current from a given $\mathbf{H}$

$$
\mathbf{H}=\frac{2}{\pi\rho}\left[1+\frac{10^7\rho^3}{6}\right]\mathbf{a}_\phi+8\mathbf{a}_z
\quad(0\le\rho\le 0.01),
$$

$$
\mathbf{H}=\frac{16}{3\pi\rho}\,\mathbf{a}_\phi+8\mathbf{a}_z
\quad(\rho>0.01),
$$

in A/m.

Inside, $\rho H_\phi=2/\pi+(10^7/(3\pi))\rho^3$. One derivative:

$$
J_z=\frac{1}{\rho}\frac{d}{d\rho}(\rho H_\phi)=\frac{10^7\rho}{\pi}.
$$

The $8\mathbf{a}_z$ has zero curl. So $\mathbf{J}=(10^7\rho/\pi)\,\mathbf{a}_z$ for $\rho<0.01$, and $\mathbf{J}=\mathbf{0}$ outside.

At $\rho=0$ the volume density is $0$. The filament is

$$
\lim_{\rho\to 0}2\pi\rho H_\phi=4\,\mathrm{A}
$$

along $+z$. The largest distributed density is at $\rho=0.01$: $|\mathbf{J}|_{\max}=10^5/\pi=3.18\times 10^4\,\mathrm{A/m^2}$.

### Q3. Lossless wave

$\sigma=0$, $\mu_r=1$,

$$
\mathbf{E}=800\sin(10^6 t-0.01z)\,\mathbf{a}_y\quad\mathrm{V/m}.
$$

$$
v=10^8,\quad\varepsilon_r=9,\quad\eta=125.7\,\Omega,
$$

$$
\mathbf{H}=-6.366\sin(10^6 t-0.01z)\,\mathbf{a}_x\quad\mathrm{A/m}.
$$

### Q4. Sliding bar, $B$ and the area both changing

$\mathbf{B}=6\cos(10t)\,\mathbf{a}_x\,\mathrm{mWb/m^2}$. The bar’s speed is $2\cos(10t)\,\mathrm{m/s}$ along $y$. At $t=0$ the bar is on the $z$-axis, which is equilibrium. The loop is $5\,\mathrm{m}$ along $z$ and $10\,\mathrm{m}$ along $y$ at equilibrium. Find the induced voltage.

Convert first: $B=6\times 10^{-3}\cos(10t)\,\mathrm{T}$. The position is the integral of the speed, $y=0.2\sin(10t)$.

$$
A=5(10+0.2\sin 10t).
$$

$$
\Psi=0.3\cos(10t)+0.003\sin(20t)\ \mathrm{Wb}.
$$

$$
v=3\sin(10t)-0.06\cos(20t)\ \mathrm{V}.
$$

The first term is $B$ changing over $50\,\mathrm{m^2}$. The second term is the motion. Dropping the milli makes every term $1000$ times too big.

### Q5. Displacement current of a wave

$$
\mathbf{J}_d=5\cos(2\times 10^8 t-kz)\,\mathbf{a}_x\quad\mu\mathrm{A/m^2},
$$

$\sigma=0$, $\mu=4\mu_0$, $\varepsilon=5\varepsilon_0$. Find $\mathbf{D}$, $\mathbf{E}$, $\mathbf{H}$, $\mathbf{B}$, and $k$.

$\mathbf{J}_d=\partial\mathbf{D}/\partial t$, so integrate in time. $\omega=2\times 10^8$, and $5\,\mu\mathrm{A/m^2}$ is $5\times 10^{-6}$.

$$
\mathbf{D}=\frac{5\times 10^{-6}}{\omega}\sin(\omega t-kz)\,\mathbf{a}_x
=2.5\times 10^{-14}\sin(\omega t-kz)\,\mathbf{a}_x.
$$

$$
\mathbf{E}=\mathbf{D}/\varepsilon=5.66\times 10^{-4}\sin(\omega t-kz)\,\mathbf{a}_x\ \mathrm{V/m}.
$$

$$
k=\omega\sqrt{\mu\varepsilon}=2.98\,\mathrm{rad/m},\qquad
\eta=\eta_0\sqrt{4/5}=337\,\Omega.
$$

Travel $+z$ and $\mathbf{E}$ along $x$ put $\mathbf{H}$ along $y$:

$$
\mathbf{H}=1.68\times 10^{-6}\sin(\omega t-kz)\,\mathbf{a}_y\ \mathrm{A/m},
$$

$$
\mathbf{B}=\mu\mathbf{H}=8.4\times 10^{-12}\sin(\omega t-kz)\,\mathbf{a}_y\ \mathrm{T}.
$$

### Q6. Two dielectrics

$z=0$. For $z>0$, $\varepsilon_r=4$. For $z<0$, $\varepsilon_r=3$.

$$
\mathbf{E}_1=5\mathbf{a}_x-2\mathbf{a}_y+3\mathbf{a}_z\quad\mathrm{kV/m}.
$$

$$
\mathbf{E}_2=5\mathbf{a}_x-2\mathbf{a}_y+4\mathbf{a}_z\quad\mathrm{kV/m}.
$$

Angles with the interface: $29.1^\circ$ and $36.6^\circ$.

### Q7. Distilled water, ratio near 1

$\mu_r=1$, $\varepsilon_r=50$, $\sigma=20\,\mathrm{S/m}$, $\omega=10^{11}\,\mathrm{rad/s}$. Find $\alpha$, $\beta$, $\eta_c$, and $\delta$.

$$
\omega\varepsilon=44.2,\qquad\frac{\sigma}{\omega\varepsilon}=0.45.
$$

The ratio is near $1$. Do not use the $45^\circ$ conductor shortcut. The general square roots give

$$
\alpha=521\,\mathrm{Np/m},\quad\beta=2414\,\mathrm{rad/m},\quad
\eta_c=50.9\angle 12.2^\circ\,\Omega,\quad\delta=1.92\,\mathrm{mm}.
$$

The next question hands you the rounded set $\alpha=520.3$, $\beta=2415$, $\eta=50.86\angle 12.16^\circ$. Use those once they are printed.

### Q8. Power at $z=1\,\mathrm{mm}$

$\alpha=520.3\,\mathrm{Np/m}$, $\beta=2415\,\mathrm{rad/m}$, $\eta=50.86\angle 12.16^\circ\,\Omega$, and the peak at $z=0$ is $E_{x0}=100\,\mathrm{V/m}$, travel $+z$.

$$
\alpha z=0.520,\quad e^{-\alpha z}=0.594,\quad\beta z=138.4^\circ.
$$

$$
\mathbf{E}=59.4\cos(\omega t-138.4^\circ)\,\mathbf{a}_x\ \mathrm{V/m}.
$$

$\mathbf{H}$ is along $y$, smaller by $|\eta|$, and later by $12.16^\circ$:

$$
\mathbf{H}=1.17\cos(\omega t-150.6^\circ)\,\mathbf{a}_y\ \mathrm{A/m}.
$$

$$
S_{\mathrm{av}}=\frac12\times 59.4\times 1.17\times\cos 12.16^\circ=34.0\,\mathrm{W/m^2}
$$

along $+z$.

### Q9. 300 MHz phasor in free space

$$
\mathbf{E}_s=(20+j50)(\mathbf{a}_x+2\mathbf{a}_y)e^{-j\beta z}\quad\mathrm{V/m}.
$$

$$
\omega=1.885\times 10^9,\quad v=c,\quad\lambda=1\,\mathrm{m},\quad\beta=2\pi.
$$

$|20+j50|=\sqrt{2900}=53.85$ and the phase is $\tan^{-1}(50/20)=68.2^\circ$. Both components share that phase, so the wave is linearly polarised along $\mathbf{a}_x+2\mathbf{a}_y$.

$$
\mathbf{E}=53.85\cos(\omega t-\beta z+68.2^\circ)\,(\mathbf{a}_x+2\mathbf{a}_y)\ \mathrm{V/m}.
$$

At $t=1\,\mathrm{ns}$, $z=10\,\mathrm{cm}$: $\omega t=108^\circ$, $\beta z=36^\circ$, so the cosine argument is $140.2^\circ$ and $\cos 140.2^\circ=-0.768$.

$$
\mathbf{E}=-41.4\,\mathbf{a}_x-82.8\,\mathbf{a}_y\ \mathrm{V/m}.
$$

The direction $\mathbf{a}_x+2\mathbf{a}_y$ has length $\sqrt{5}$, so

$$
|\mathbf{E}|_{\max}=53.85\sqrt{5}=120.4\,\mathrm{V/m},\qquad
|\mathbf{H}|_{\max}=\frac{120.4}{120\pi}=0.319\,\mathrm{A/m}.
$$

### Q10. Cylindrical $\mathbf{D}$

$$
\mathbf{D}=2\rho(z+1)\cos\phi\,\mathbf{a}_\rho
-\rho(z+1)\sin\phi\,\mathbf{a}_\phi
+\rho^2\cos\phi\,\mathbf{a}_z
\quad\mu\mathrm{C/m^2}.
$$

(i) Charge density. (ii) Charge in $0<\rho<2$, $0<\phi<\pi/2$, $0<z<4$. (iii) Check that the flux through the surface equals that charge.

Cylindrical divergence:

$$
\rho_v=3(z+1)\cos\phi\quad\mu\mathrm{C/m^3}.
$$

$$
Q=\left(\int_0^2\rho\,d\rho\right)\left(\int_0^{\pi/2}\cos\phi\,d\phi\right)\left(\int_0^4 3(z+1)\,dz\right)
=2\times 1\times 36=72\,\mu\mathrm{C}.
$$

Face by face the outward flux is $96$ on $\rho=2$, $-24$ on $\phi=\pi/2$, $+4$ on $z=4$, $-4$ on $z=0$, and $0$ on $\rho=0$ and $\phi=0$. The sum is $72\,\mu\mathrm{C}$.

### Q11. Ring, then two point charges

A ring $y^2+z^2=4$, $x=0$, carries $5\,\mu\mathrm{C/m}$. (i) Find $\mathbf{D}$ at $P(3,0,0)$. (ii) Two equal charges are added at $(0,-3,0)$ and $(0,3,0)$ so that $\mathbf{D}=\mathbf{0}$ at $P$. Find each charge.

The ring has radius $2\,\mathrm{m}$. Total charge $Q=5\times 10^{-6}\times 2\pi\times 2=6.28\times 10^{-5}\,\mathrm{C}$.

$P$ is on the axis. Distance from any ring element to $P$ is $\sqrt{13}$. The pieces perpendicular to the axis cancel. The surviving piece is $\cos\alpha=3/\sqrt{13}$.

$$
D_x=\frac{Q\cdot 3}{4\pi(\sqrt{13})^3}=0.320\,\mu\mathrm{C/m^2}
$$

along $+x$.

Each point charge is $3\sqrt{2}\,\mathrm{m}$ from $P$ if it sits at $(0,\pm 3,0)$ and $P$ is $(3,0,0)$: distance $\sqrt{9+9}=\sqrt{18}=3\sqrt{2}$. Their $y$-pieces cancel. To cancel the ring’s $D_x$, each charge is

$$
Q=-51.2\,\mu\mathrm{C}.
$$
