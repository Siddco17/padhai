---
tags: [course/emft, summary]
aliases: [EMFT summary, EMFT cold sheet]
---

# Electromagnetic Fields — cold summary

Thu 26 Nov, 2–5 pm. Numerical blocks, in endsem-weight order: [[sem3/04-emft/notes/endsem-blocks/00-one-day|one-day order]]. Physics is the hole this sheet fills first. Practice for the vector and Gauss blocks is [[sem3/04-emft/notes/crash-course|the crash course]]. The 10 Nov syllabus runs through a wave in a conducting medium and stops before reflection and standing-wave ratio.

## The whole subject

Charges push on other charges. Moving charges (currents) push sideways on other moving charges. A field is the way to talk about that push at every point in space, before you name the second charge.

- $\mathbf{E}$ is the electric field: force per unit charge.
- $\mathbf{D}=\varepsilon\mathbf{E}$ is the same field counted so that its flux equals free charge.
- $\mathbf{B}$ is the magnetic field: the thing a moving charge feels.
- $\mathbf{H}$ is $\mathbf{B}/\mu$ in a linear medium, and it is what Ampere’s law is usually written for.

When the fields change with time, a changing magnetic field makes an electric field (Faraday), and a changing electric field makes a magnetic field (displacement current). Those two facts together are a wave. The maths underneath is three questions about an arrow: how fast a scalar rises, how much arrow leaves a volume, and how much arrow circulates around a loop.

## 1. Arrows

A scalar is one number at a point (potential, charge density). A vector is a magnitude and a direction (force, $\mathbf{E}$). In Cartesian coordinates

$$
\mathbf{A}=A_x\mathbf{a}_x+A_y\mathbf{a}_y+A_z\mathbf{a}_z,
\qquad
|\mathbf{A}|=\sqrt{A_x^2+A_y^2+A_z^2},
\qquad
\hat{\mathbf{A}}=\mathbf{A}/|\mathbf{A}|.
$$

Sadiku’s $\mathbf{a}_x$ is the unit vector along $x$. The hat has length 1.

**Dot product** $\mathbf{A}\cdot\mathbf{B}=|\mathbf{A}||\mathbf{B}|\cos\theta=A_xB_x+A_yB_y+A_zB_z$ measures how much of $\mathbf{A}$ lies along $\mathbf{B}$. Work along a path is $\int\mathbf{F}\cdot d\mathbf{l}$. Flux through a surface is $\int\mathbf{A}\cdot d\mathbf{S}$. Perpendicular vectors have dot product 0.

The projection of $\mathbf{A}$ onto $\mathbf{B}$ has length $\mathbf{A}\cdot\hat{\mathbf{B}}$. Example: $\mathbf{A}=5\mathbf{a}_x+\mathbf{a}_y+3\mathbf{a}_z$, $\mathbf{B}=2\mathbf{a}_x+2\mathbf{a}_y+2\mathbf{a}_z$. Then $\mathbf{A}\cdot\mathbf{B}=18$, $|\mathbf{B}|=2\sqrt{3}$, and the scalar projection is $3\sqrt{3}$.

**Cross product** $\mathbf{A}\times\mathbf{B}$ is perpendicular to both, with length $|\mathbf{A}||\mathbf{B}|\sin\theta$, direction by the right-hand rule. Its magnitude is the area of the parallelogram. On paper it is the $3\times 3$ determinant with $\mathbf{a}_x,\mathbf{a}_y,\mathbf{a}_z$ in the first row.

Pick the coordinate system that matches the symmetry. Cartesian for boxes and uniform fields along an axis. Cylindrical $(\rho,\phi,z)$ for wires and cylinders: $\rho$ is the distance from the $z$-axis. Spherical $(r,\theta,\phi)$ for point charges and balls: $r$ is the distance from the origin.

## 2. Gradient, divergence, curl

**Gradient** $\nabla V$ points in the direction $V$ increases fastest, and its magnitude is the slope. The electric field points downhill:

$$
\mathbf{E}=-\nabla V.
$$

**Divergence** $\nabla\cdot\mathbf{A}$ is the net flux leaving a tiny volume, per volume. Positive divergence means a source sits there. The divergence theorem turns a surface integral into a volume integral:

$$
\oint_S\mathbf{A}\cdot d\mathbf{S}=\int_V(\nabla\cdot\mathbf{A})\,dv.
$$

**Curl** $\nabla\times\mathbf{A}$ measures circulation around a tiny loop. Stokes turns a loop integral into a surface integral:

$$
\oint_C\mathbf{A}\cdot d\mathbf{l}=\int_S(\nabla\times\mathbf{A})\cdot d\mathbf{S}.
$$

Two identities show up every time Maxwell is checked: the curl of any gradient is $\mathbf{0}$, and the divergence of any curl is $0$. The Laplacian $\nabla^2 V=\nabla\cdot(\nabla V)$ is the divergence of the gradient.

The component formulas change with the coordinate system. Use the sheet for cylindrical and spherical. The meanings above do not change.

## 3. Charges and Gauss’s law

Coulomb’s law is the field of a point charge. In free space, with $k=9\times 10^9$ and $\varepsilon_0=10^{-9}/(36\pi)$,

$$
\mathbf{E}=\frac{Q}{4\pi\varepsilon_0 r^2}\mathbf{a}_r,
\qquad
V=\frac{Q}{4\pi\varepsilon_0 r}
$$

if $V(\infty)=0$. Several charges: add the vectors for $\mathbf{E}$, add the scalars for $V$.

Gauss’s law is the same fact integrated. The flux of $\mathbf{D}$ out of a closed surface equals the free charge inside:

$$
\oint\mathbf{D}\cdot d\mathbf{S}=Q_{\mathrm{enc}},
\qquad
\nabla\cdot\mathbf{D}=\rho_v.
$$

Use it to *find* $\mathbf{D}$ only when symmetry makes $\mathbf{D}$ constant on the surface and perpendicular to it (or zero on the ends). Then flux is $D$ times area.

| Source | Surface | Result |
|---|---|---|
| Point charge, or outside any spherical ball of total charge $Q$ | sphere | $D=Q/(4\pi r^2)$ |
| Uniform ball of density $\rho_v$, inside, at radius $r$ | sphere | $D=\rho_v r/3$ |
| Infinite line, charge per length $\rho_L$ | cylinder | $D=\rho_L/(2\pi\rho)$ |
| Infinite sheet, charge per area $\rho_S$ | pillbox | $D=\rho_S/2$ on each side |

Then $\mathbf{E}=\mathbf{D}/\varepsilon$. Outside a uniform sphere the field is the point-charge field of the total charge, placed at the centre. Inside, it grows linearly with $r$, and it is 0 at the centre. A conductor in electrostatics has $\mathbf{E}=0$ inside the conducting material, and any net charge sits on the surface.

**Potential** from the field, when $\nabla\times\mathbf{E}=\mathbf{0}$ so the path does not matter:

$$
V_A-V_B=-\int_B^A\mathbf{E}\cdot d\mathbf{l}.
$$

Work done by an external agent carrying a charge $Q$ slowly from $A$ to $B$ is $Q(V_B-V_A)$.

A **dipole** is $+Q$ and $-Q$ separated by a small vector $\mathbf{d}$ from the negative charge to the positive one, $\mathbf{p}=Q\mathbf{d}$. Far away the two Coulomb fields nearly cancel, and what remains falls as $1/R^3$ for $\mathbf{E}$ and $1/R^2$ for $V$:

$$
V=\frac{\mathbf{p}\cdot\mathbf{a}_R}{4\pi\varepsilon_0 R^2}.
$$

Energy stored in an electric field is $W_E=\frac{\varepsilon}{2}\int E^2\,dv$.

Line, ring, and disc are Coulomb problems when you cannot use Gauss: write $dQ$, write the vector $d\mathbf{E}$ (symmetry often kills a component), and integrate. A ring of charge on the axis has only a $z$-component. A disc is a stack of rings.

## 4. Steady currents and magnetic fields

A steady current is charges drifting at constant speed. It makes a magnetic field and no accumulating charge.

**Biot–Savart** is Coulomb’s law for a current element:

$$
d\mathbf{H}=\frac{I\,d\mathbf{l}\times\mathbf{a}_R}{4\pi R^2}.
$$

The cross product is why the field of a straight wire circles the wire. On the axis of a loop, the radial pieces cancel and $\mathbf{H}$ is along the axis.

**Ampere’s law** is the magnetic Gauss, for circulation rather than flux:

$$
\oint\mathbf{H}\cdot d\mathbf{l}=I_{\mathrm{enc}},
\qquad
\nabla\times\mathbf{H}=\mathbf{J}
$$

in statics. Use it when symmetry makes $H$ constant on the path: infinite wire $H=I/(2\pi\rho)$, infinite current sheet, solenoid $H=nI$ inside and 0 outside, toroid $H=NI/(2\pi\rho)$.

Magnetic flux density is $\mathbf{B}=\mu\mathbf{H}$ in a linear medium. Flux through a surface is $\int\mathbf{B}\cdot d\mathbf{S}$, and $\nabla\cdot\mathbf{B}=0$: magnetic field lines close. There is no magnetic charge. The vector potential $\mathbf{A}$ is defined so $\mathbf{B}=\nabla\times\mathbf{A}$; you can name it and move on unless a question asks for it.

## 5. Faraday, and all four Maxwell equations

A changing magnetic flux induces an electric field around the loop that bounds the surface:

$$
\oint\mathbf{E}\cdot d\mathbf{l}=-\frac{d}{dt}\int\mathbf{B}\cdot d\mathbf{S}.
$$

Lenz’s law is the minus sign: the induced current, if the path conducts, makes its own field opposing the change.

A sliding bar on rails is the standard numerical. Flux is $B$ times the area of the loop. If the bar moves at speed $u$ and the width is $\ell$, the area changes at rate $\ell u$, so the induced voltage has magnitude $B\ell u$.

Ampere’s law as written in section 4 fails for a charging capacitor: there is current in the wire and none between the plates, so the circulation would depend on which surface you chose. Maxwell’s fix is **displacement current** $I_d=\int\partial\mathbf{D}/\partial t\cdot d\mathbf{S}$. Between the plates it equals the conduction current in the wire.

The four equations, point form, are the whole course in four lines.

$$
\nabla\cdot\mathbf{D}=\rho_v,
\qquad
\nabla\cdot\mathbf{B}=0,
\qquad
\nabla\times\mathbf{E}=-\frac{\partial\mathbf{B}}{\partial t},
\qquad
\nabla\times\mathbf{H}=\mathbf{J}+\frac{\partial\mathbf{D}}{\partial t}.
$$

In a linear medium, $\mathbf{D}=\varepsilon\mathbf{E}$, $\mathbf{B}=\mu\mathbf{H}$, $\mathbf{J}=\sigma\mathbf{E}$. Statics is these equations with every time derivative set to 0: Gauss, magnetic Gauss, $\nabla\times\mathbf{E}=0$, and Ampere.

## 6. The wave

Take the curl of Faraday’s equation, use a vector identity, and substitute Ampere. In a region with no free charge the result is the wave equation. A **uniform plane wave** is the simplest solution: $\mathbf{E}$ and $\mathbf{H}$ depend on time and on one space coordinate, they are perpendicular to each other, and both are perpendicular to the direction of travel.

In a lossless medium the wave keeps its shape and travels at

$$
v=\frac{1}{\sqrt{\mu\varepsilon}},
\qquad
\eta=\sqrt{\frac{\mu}{\varepsilon}},
\qquad
\beta=\omega\sqrt{\mu\varepsilon}.
$$

$\eta$ is the intrinsic impedance: the ratio of the electric-field amplitude to the magnetic-field amplitude. In free space $\eta_0\approx 377\,\Omega$ and $v=c=3\times 10^8\,\mathrm{m/s}$. A snapshot is $\cos(\omega t-\beta z)$ for a wave going in $+z$. The wavelength is $2\pi/\beta$.

Power flow is the Poynting vector $\mathbf{S}=\mathbf{E}\times\mathbf{H}$, in watts per square metre, pointing in the direction of travel. For a sinusoidal wave in a lossless medium the time average is $\frac12|\mathbf{E}|^2/\eta$ when $|\mathbf{E}|$ is the peak.

In a **conducting** medium the wave also decays as it travels. The propagation constant is

$$
\gamma=\alpha+j\beta=\sqrt{j\omega\mu(\sigma+j\omega\varepsilon)}.
$$

$\alpha$ is the attenuation in nepers per metre. The field falls as $e^{-\alpha z}$. The **skin depth** $\delta=1/\alpha$ is the distance over which it falls to $1/e$.

A **good conductor** means $\sigma\gg\omega\varepsilon$ (metal, and also seawater at ordinary radio frequencies). Then

$$
\alpha=\beta=\sqrt{\frac{\omega\mu\sigma}{2}},
\qquad
\delta=\sqrt{\frac{2}{\omega\mu\sigma}},
\qquad
\eta_c=(1+j)\sqrt{\frac{\omega\mu}{2\sigma}}.
$$

The $(1+j)$ says $\mathbf{E}$ and $\mathbf{H}$ are $45^\circ$ out of phase inside a good conductor. Distilled water and freshwater are the May 2023 numericals: compute $\sigma$ against $\omega\varepsilon$ before you decide which formula to use. If $\sigma$ is not much larger than $\omega\varepsilon$, use the general square root for $\gamma$, not the good-conductor shortcut.

Reflection at an interface, the reflection coefficient, and standing waves are the next chapter. They are on the lecture plan and off the 10 Nov list.

## Morning card

1. Dot is “how much along.” Cross is “perpendicular, area.” $|\mathbf{A}|$ and $\hat{\mathbf{A}}$ for one vector.
2. Gauss, three cases: point $Q/(4\pi\varepsilon r^2)$, line $\rho_L/(2\pi\varepsilon\rho)$, uniform sphere inside $\rho_v r/(3\varepsilon)$ and outside like a point charge.
3. The four Maxwell equations, from a blank page.
4. One conductor: $\delta=\sqrt{2/(\omega\mu\sigma)}$, and $\alpha=\beta=1/\delta$. Check $\sigma\gg\omega\varepsilon$ before using it.
5. $\mathbf{S}=\mathbf{E}\times\mathbf{H}$. Lossless average power $\frac12|E|^2/\eta$, $\eta=\sqrt{\mu/\varepsilon}$.
